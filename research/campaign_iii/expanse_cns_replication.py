"""Campaign III study X1: independent-seed replication of a locked Supermix-Expanse-v2 CNS-lab hypothesis.

Runs the unmodified native `expanse/cns_lab/run_lab.py` for every arm of one LOCKED hypothesis on one seed of its
panel. For replication, R-CNS-006 is H-CNS-006 copied byte-for-byte except id, notes and a new seed panel (11,12,13),
locked with the lab's own `prereg.py lock` before any run (the native lab refuses unlocked full runs). Frozen v3 trunk SHA-256 is checked against the value recorded in the historical locked runs.
Primary (fixed before running): the hypothesis' own primary metric and direction (val_nats_per_char_pooled,
lower is better), treatment arm minus control arm, paired by seed.
"""
import argparse
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

PIN = "33e38a279c86bccdb1e5680f15f193d61a3f71cb"
TRUNK_SHA = "e3acba03bf0ba3c03e1f244a10898eadd27b7dfef3bd9ec8d4faecb671abf13f"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", type=Path, required=True)
    ap.add_argument("--hypothesis", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--output", type=Path, required=True)
    a = ap.parse_args()
    rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=a.repo, text=True).strip()
    trunk = a.repo / "expanse/checkpoints/supermix_expanse_v3.pt"
    h = hashlib.sha256()
    with trunk.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    if rev != PIN or h.hexdigest() != TRUNK_SHA:
        raise SystemExit(f"pin mismatch rev={rev} trunk={h.hexdigest()}")
    lab = a.repo / "expanse/cns_lab"
    hyp = json.loads((lab / "hypotheses" / f"{a.hypothesis}.json").read_text())
    if a.seed not in hyp["seeds"] or not (lab / "hypotheses" / f"{a.hypothesis}.lock.json").exists():
        raise SystemExit("seed must belong to a LOCKED hypothesis panel (the native lab refuses unlocked full runs)")
    runs_dir = a.output.parent / f"{a.output.stem}_runs"
    rows = []
    arms = [hyp["treatment_arm"], hyp["control_arm"]]
    if a.seed % 2:
        arms.reverse()
    for arm in arms:
        t0 = time.perf_counter()
        p = subprocess.run([sys.executable, "run_lab.py", "--hypothesis", a.hypothesis, "--arm", arm, "--seed", str(a.seed),
                            "--threads", str(a.threads), "--runs", str(runs_dir)],
                           cwd=lab, capture_output=True, text=True)
        if p.returncode:
            raise SystemExit(f"{arm} failed: {p.stderr[-2000:]}")
        metrics = sorted(runs_dir.glob("*/metrics.json"), key=lambda x: x.stat().st_mtime)[-1]
        m = json.loads(metrics.read_text())
        final = m["evals"][-1] if isinstance(m["evals"], list) else m["evals"]
        rows.append(dict(arm=arm, seed=a.seed, run_key=m["run_key"], steps_done=m["steps_done"], wall_minutes=m["wall_minutes"],
                         peak_rss_mb=m["peak_rss_mb"], final_eval=final, train_log=m.get("train_log"),
                         metrics_sha256=hashlib.sha256(metrics.read_bytes()).hexdigest(), seconds=time.perf_counter() - t0))
    out = dict(hypothesis=a.hypothesis, primary_metric=hyp["primary_metric"], direction=hyp["direction"],
               treatment_arm=hyp["treatment_arm"], control_arm=hyp["control_arm"], repo_revision=rev, trunk_sha256=TRUNK_SHA,
               locked_seeds=hyp["seeds"], replication_seed=a.seed, rows=rows)
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(out, indent=2, default=str))
    print(json.dumps({"steps": sum(r["steps_done"] for r in rows), "native_counter": "cns_lab_steps_done"}))


if __name__ == "__main__":
    main()
