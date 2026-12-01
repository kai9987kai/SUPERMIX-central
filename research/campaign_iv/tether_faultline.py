"""Campaign IV: combined fault-tolerant specialist architecture -- Tether receivers + FAULTLINE panel selection.

Pool per seed (native Tether v2 receivers, pinned 5edc921, native `_train_receiver`, unmodified):
  3 x IIT receivers + 3 x Tether receivers, distinct init/data-stream sub-seeds.
Unseen data: new digit partition data_seed 3141 (disjoint from archived 1729 and C-III 2718 splits).
Naturally correlated failures: native damage_two and damage_common (all three experts emit the SAME fabricated class).
Systems (all evaluated on the test images):
  single_iit, single_tether                     -- 1 receiver of compute
  ens_iit3, ens_tether3                         -- conventional deep ensembles (mean softmax), 3 receivers
  fl_joint3                                     -- FAULTLINE select_panel(policy='joint') over the 6-member pool, size 3,
                                                   calibrated ONLY on validation images; panel output = plurality vote
  fl_accuracy3                                  -- FAULTLINE policy='accuracy' (pick 3 individually best), same pool
  (fl_* train 6 receivers: compute 2x the 3-member ensembles; reported as such)
Metrics per condition: accuracy, ECE (15 bins; vote systems use vote share as confidence), and worst-condition accuracy.
Recovery = damage accuracy / clean heldout_independent accuracy.
"""
import argparse, json, subprocess, sys, time
from pathlib import Path
import numpy as np

TPIN, FPIN = "5edc921e94265dbb68d1a37bd989e3f45f01dbbd", "b7ae1b9e97a3258cbc44c44e928d7e937487a9f8"
CONDS = ("heldout_independent", "heldout_reversed", "seen_independent", "damage_one", "damage_two", "damage_common")


def ece(conf, correct, bins=15):
    e, edges = 0.0, np.linspace(0, 1, bins + 1)
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = (conf > lo) & (conf <= hi)
        if m.any():
            e += m.mean() * abs(conf[m].mean() - correct[m].mean())
    return float(e)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tether", type=Path, required=True); ap.add_argument("--faultline", type=Path, required=True)
    ap.add_argument("--seed", type=int, required=True); ap.add_argument("--output", type=Path, required=True)
    a = ap.parse_args()
    for repo, pin in ((a.tether, TPIN), (a.faultline, FPIN)):
        rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo, text=True).strip()
        if rev != pin:
            raise SystemExit(f"{repo} at {rev} != {pin}")
    sys.path[:0] = [str(a.tether), str(a.faultline)]
    import torch
    import tether.experiment as E
    from tether.data import load_digits_split, fit_donors
    from faultline.core import select_panel
    torch.set_num_threads(2)
    cfg = E.StudyConfig(seeds=(a.seed,), arms=("iit", "tether"), data_seed=3141, phase="confirmation", protocol="v2")
    split = load_digits_split(seed=cfg.data_seed)
    bank, post, donor_metrics = fit_donors(split, seed=E._event_seed(a.seed, "donors"), steps=cfg.donor_steps)
    post = post.detach()
    t0 = time.perf_counter()
    members = []
    for arm in ("iit", "tether"):
        for k in range(3):
            sub = a.seed * 10 + k
            model, tr = E._train_receiver(post, split, cfg, sub, arm)
            members.append(dict(id=f"{arm}{k}", arm=arm, model=model, selected_step=tr["selected_step"], curve=tr["history"]))
    train_sec = time.perf_counter() - t0

    def probs(model, b):
        with torch.no_grad():
            return torch.softmax(model(b["donors"], b["query"], b["context"]), -1).numpy()

    def batches(validation):
        c2 = E.StudyConfig(**{**cfg.__dict__, "phase": "development" if validation else "confirmation"})
        return {c: E._batch(post, split, c2, a.seed, c, validation=validation) for c in CONDS}
    val, test = batches(True), batches(False)
    P = {s: {c: [probs(m["model"], b[c]) for m in members] for c in CONDS} for s, b in (("val", val), ("test", test))}
    Y = {s: {c: b[c]["target"].numpy() for c in CONDS} for s, b in (("val", val), ("test", test))}

    comps = [{"id": m["id"]} for m in members]
    cal = [dict(id=f"{c}:{i}", condition=c, truth=1, predictions=[int(P["val"][c][j][i].argmax() == Y["val"][c][i]) for j in range(6)])
           for c in CONDS for i in range(len(Y["val"][c]))]
    panels = {pol: list(select_panel(comps, cal, 3, pol)) for pol in ("joint", "accuracy")}

    def vote(idx, c):
        pr = np.stack([P["test"][c][j] for j in idx]); preds = pr.argmax(-1)
        out, conf = [], []
        for i in range(preds.shape[1]):
            cnt = np.bincount(preds[:, i], minlength=pr.shape[-1]); top = np.flatnonzero(cnt == cnt.max())
            pick = top[np.argmax(pr[:, i, top].mean(0))] if len(top) > 1 else top[0]
            out.append(pick); conf.append(cnt[pick] / len(idx))
        return np.array(out), np.array(conf)

    systems = {"single_iit": ("mean", [0]), "single_tether": ("mean", [3]), "ens_iit3": ("mean", [0, 1, 2]),
               "ens_tether3": ("mean", [3, 4, 5]), "fl_joint3": ("vote", panels["joint"]), "fl_accuracy3": ("vote", panels["accuracy"])}
    res = {}
    for name, (kind, idx) in systems.items():
        r = {}
        for c in CONDS:
            y = Y["test"][c]
            if kind == "mean":
                p = np.mean([P["test"][c][j] for j in idx], 0); pred, conf = p.argmax(-1), p.max(-1)
            else:
                pred, conf = vote(idx, c)
            corr = (pred == y).astype(float)
            r[c] = dict(acc=float(corr.mean()), ece=ece(conf, corr))
        r["worst_acc"] = min(r[c]["acc"] for c in CONDS)
        r["worst_condition"] = min(CONDS, key=lambda c: r[c]["acc"])
        r["recovery_damage_two"] = r["damage_two"]["acc"] / r["heldout_independent"]["acc"]
        r["recovery_damage_common"] = r["damage_common"]["acc"] / r["heldout_independent"]["acc"]
        r["members"] = [members[j]["id"] for j in idx]
        r["receivers_trained"] = 6 if name.startswith("fl_") else len(idx)
        res[name] = r
    out = dict(seed=a.seed, data_seed=cfg.data_seed, pins=dict(tether=TPIN, faultline=FPIN), panels={k: [members[j]["id"] for j in v] for k, v in panels.items()},
               systems=res, donor_metrics=donor_metrics, training_seconds=train_sec,
               learning_curves={m["id"]: dict(selected_step=m["selected_step"], history=m["curve"]) for m in members})
    a.output.parent.mkdir(parents=True, exist_ok=True); a.output.write_text(json.dumps(out, indent=1, default=float))
    print(json.dumps({"steps": 6 * cfg.steps, "native_counter": "tether_receiver_optimizer_steps"}))


if __name__ == "__main__":
    main()
