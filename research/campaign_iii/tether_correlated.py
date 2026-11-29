"""Campaign III study T1: Tether vs IIT under realistic correlated specialist failures.

Runs the unmodified native `tether.experiment.run_study` (protocol v2, confirmation phase = test images)
on new receiver seeds and a NEW digit partition (data_seed 2718, disjoint from the archived 1729 split).
Adds one evaluation-only condition at runtime (no source edits; the native source manifest check still passes):
  damage_two_correlated : the same two experts that `damage_two` corrupts, forced to report the SAME
                          fabricated class (native damage_two already agrees whenever both experts' argmax agree;
                          the disagreement rate is logged)
  damage_two_soft       : the same two experts emit a plausible wrong posterior (0.6 x fabricated one-hot + 0.4 x
                          their clean posterior) instead of a 0.991 one-hot -- a subtler, more realistic failure
Primary: tether minus iit accuracy on damage_two_soft (prespecified). Secondary: damage_two_correlated, damage_two,
damage_common, heldout_independent (clean cost).
"""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

PIN = "5edc921e94265dbb68d1a37bd989e3f45f01dbbd"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tether", type=Path, required=True)
    ap.add_argument("--seeds", required=True)
    ap.add_argument("--output", type=Path, required=True)
    a = ap.parse_args()
    rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=a.tether, text=True).strip()
    if rev != PIN:
        raise SystemExit(f"Tether revision {rev} != {PIN}")
    sys.path.insert(0, str(a.tether))
    import torch
    import tether.experiment as E

    E.CONDITIONS_V2["damage_two_correlated"] = ("heldout", "independent", 2, True)
    E.CONDITIONS_V2["damage_two_soft"] = ("heldout", "independent", 2, True)
    native_batch = E._batch
    agreement = []

    def batch(posteriors, split, config, seed, condition, **kw):
        if condition not in ("damage_two_correlated", "damage_two_soft"):
            return native_batch(posteriors, split, config, seed, condition, **kw)
        b = dict(native_batch(posteriors, split, config, seed, "damage_two", **kw))
        rows = torch.arange(len(b["donors"]))
        src = b["query"][:, 0]
        e0, e1 = b["damaged_experts"][:, 0], b["damaged_experts"][:, 1]
        if condition == "damage_two_correlated":
            differ = (b["donors"][rows, src, e0].argmax(-1) != b["donors"][rows, src, e1].argmax(-1)).float().mean().item()
            agreement.append(dict(seed=seed, native_fabrication_disagreement_rate=differ))
            for key in ("donors", "relevant", "irrelevant"):
                b[key] = b[key].clone()
                b[key][rows, src, e1] = b[key][rows, src, e0]
        else:
            # Same task batch as heldout_independent (the native damaged path reuses that event seed).
            clean = native_batch(posteriors, split, config, seed, "heldout_independent", **kw)["donors"]
            for key in ("donors", "relevant", "irrelevant"):
                b[key] = b[key].clone()
                for e in (e0, e1):
                    b[key][rows, src, e] = 0.6 * b[key][rows, src, e] + 0.4 * clean[rows, src, e]
        b["manifest"] = {**b["manifest"], "campaign_iii_condition": condition}
        return b

    E._batch = batch
    seeds = tuple(int(s) for s in a.seeds.split(","))
    cfg = E.StudyConfig(seeds=seeds, arms=("passive", "iit", "tether"), protocol="v2", phase="confirmation",
                        data_seed=2718, threads=2)
    study_dir = a.output.parent / (a.output.stem + "_study")
    summary = E.run_study(cfg, study_dir)
    compact = dict(tether_revision=rev, config=summary["config"], comparisons=summary["comparisons"],
                   decision=summary["decision"],
                   rows=[{k: r[k] for k in ("seed", "arm", "metrics", "checkpoint_sha256", "trace_sha256")} | {"training_steps": cfg.steps}
                         for r in summary["rows"]],
                   native_damage_two_disagreement=agreement,
                   summary_sha256=hashlib.sha256((study_dir / "summary.json").read_bytes()).hexdigest())
    a.output.write_text(json.dumps(compact, indent=2, default=str))
    steps = len(summary["rows"]) * cfg.steps + len(seeds) * cfg.donor_steps
    print(json.dumps({"steps": steps, "native_counter": "receiver_steps_plus_donor_steps"}))


if __name__ == "__main__":
    main()
