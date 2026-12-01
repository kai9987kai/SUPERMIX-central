"""Campaign IV: ONEIRIS long continuation, one seed per job.

Continued arm:  native train to 600 -> native resume to 1200 -> native resume to 2400 (same SCX file; ONEIRIS uses a
                constant LR, so continuation is well-defined). Captures 600 / 1200 / 2400.
Fresh arm:      an independent seed (seed + 50000) trained from scratch for 600 and for 1200 updates = the incremental
                budgets spent by the continued arm (600->1200 costs 600 updates; 1200->2400 costs 1200).
Matched-budget contrasts: continued@1200 vs fresh@600 (same marginal compute), continued@2400 vs fresh@1200.
Also: continued@1200 vs @600 and @2400 vs @1200 (does more training still help? plateau test).
Every checkpoint: native SCX step, held-out prediction metrics on unseen test sequences (pixel/spatial MSE, drift =
temporal consistency), and the native training-loss history (learning curve). Checkpoints are kept in the work dir.
"""
import argparse, hashlib, json, subprocess, sys, time
from pathlib import Path

PIN = "941675510fc2b5bec17d763f97f879a3acdd1736"
EVAL_SEEDS = (970001, 970002, 970003, 970004, 970005, 970006, 970007, 970008)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--oneiris", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    a = ap.parse_args()
    rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=a.oneiris, text=True).strip()
    if rev != PIN:
        raise SystemExit(f"ONEIRIS revision {rev} != pinned {PIN}")
    sys.path.insert(0, str(a.oneiris))
    import torch
    torch.set_num_threads(1)
    import sonapse_oneiris.train as T
    from sonapse_oneiris.checkpoints import read
    from sonapse_oneiris.evaluation import prediction

    work = a.output.parent / f"oneiris_long_{a.seed}_ckpt"
    work.mkdir(parents=True, exist_ok=True)
    base = dict(width=12, architecture="five", batch=48, horizon=4, streams=8, lr=0.006, save_every=200)

    def describe(path):
        model, meta, _ = read(path, True)
        with torch.no_grad():
            scores = [{k: v for k, v in prediction(model, s, split="test").items() if isinstance(v, (int, float))} for s in EVAL_SEEDS]
        keys = sorted(set.intersection(*[set(s) for s in scores]))
        return dict(native_step=meta["step"], file_sha256=hashlib.sha256(Path(path).read_bytes()).hexdigest(),
                    heldout={k: sum(s[k] for s in scores) / len(scores) for k in keys}, heldout_per_sequence=scores,
                    history=meta["history"])

    rows, secs = [], {}
    c = work / "continued.scx"
    t0 = time.perf_counter()
    for i, target in enumerate((600, 1200, 2400)):
        T.train(base | dict(seed=a.seed, updates=target), c, resume=c if i else None)
        snap = work / f"continued_{target}.scx"
        snap.write_bytes(c.read_bytes())
        rows.append(dict(arm="continued", seed=a.seed, requested_step=target, **describe(snap)))
    secs["continued"] = time.perf_counter() - t0
    fseed = a.seed + 50000
    t0 = time.perf_counter()
    for target in (600, 1200):
        f = work / f"fresh_{target}.scx"
        if f.exists():
            f.unlink()
        T.train(base | dict(seed=fseed, updates=target), f)
        rows.append(dict(arm="fresh", seed=fseed, requested_step=target, **describe(f)))
    secs["fresh"] = time.perf_counter() - t0
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(dict(seed=a.seed, fresh_seed=fseed, oneiris_revision=rev, config=base, eval_seeds=EVAL_SEEDS,
                                        rows=rows, seconds=secs, checkpoint_dir=str(work)), indent=1))
    print(json.dumps({"steps": 2400 + 600 + 1200, "native_counter": "oneiris_scx_meta_step"}))


if __name__ == "__main__":
    main()
