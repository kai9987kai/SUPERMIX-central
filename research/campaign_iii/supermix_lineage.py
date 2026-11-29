"""Campaign III study L1: Supermix model lineage on a FRESH held-out problem panel (one checkpoint per job).

Runs the unmodified native scorer `source/eval_problem_solving.py` on the user's Supermix checkout (commit pinned,
working tree must be clean) for one lineage checkpoint, on novel problems from seed 4242 -- a panel never used to
select any fix (the archived v86/v87/v88/v89 comparisons used seed 65). Every model sees the identical problems, so
lineage contrasts are exact paired McNemar tests on per-problem correctness (computed in the analysis step).
Prespecified contrasts: v87 vs v86 (the archived claim), v91_cns_connectome vs v91_cns_rewired and vs v91_control
(does real wiring matter), and each later release vs v89.
"""
import argparse
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

PIN = "09fbca973d83a404550fbb85d61ab7b5ad4fc061"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--supermix", type=Path, required=True)
    ap.add_argument("--checkpoint", required=True, help="path relative to the Supermix checkout")
    ap.add_argument("--label", required=True)
    ap.add_argument("--novel", type=int, default=210)
    ap.add_argument("--seed", type=int, default=4242)
    ap.add_argument("--output", type=Path, required=True)
    a = ap.parse_args()
    rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=a.supermix, text=True).strip()
    dirty = subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=no"], cwd=a.supermix, text=True).strip()
    if rev != PIN or dirty:
        raise SystemExit(f"Supermix checkout not at clean pinned commit: rev={rev} dirty={bool(dirty)}")
    ckpt = a.supermix / a.checkpoint
    sha = hashlib.sha256(ckpt.read_bytes()).hexdigest()
    a.output.parent.mkdir(parents=True, exist_ok=True)
    replies = a.output.with_suffix(".replies.jsonl")
    receipt = a.output.with_suffix(".native_receipt.json")
    t0 = time.perf_counter()
    subprocess.run([sys.executable, "source/eval_problem_solving.py", "--checkpoint", str(ckpt), "--novel", str(a.novel),
                    "--seen", "0", "--seed", str(a.seed), "--dump_replies", str(replies), "--output", str(receipt)],
                   cwd=a.supermix, check=True, capture_output=True, text=True)
    secs = time.perf_counter() - t0
    rows = [json.loads(l) for l in replies.read_text(encoding="utf-8").splitlines() if l.strip()]
    per_task = {}
    for r in rows:
        t = per_task.setdefault(r["task"], [0, 0])
        t[0] += bool(r["correct"]); t[1] += 1
    out = dict(label=a.label, checkpoint=a.checkpoint, checkpoint_sha256=sha, supermix_revision=rev, panel_seed=a.seed,
               n=len(rows), correct=sum(bool(r["correct"]) for r in rows), per_task=per_task, seconds=secs,
               replies_sha256=hashlib.sha256(replies.read_bytes()).hexdigest(),
               native_receipt_sha256=hashlib.sha256(receipt.read_bytes()).hexdigest())
    a.output.write_text(json.dumps(out, indent=2))
    print(json.dumps({"steps": 0, "native_counter": "evaluation_only", "environment_interactions": len(rows)}))


if __name__ == "__main__":
    main()
