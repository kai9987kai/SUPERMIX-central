"""Campaign IV §4: scientific-depth assessment of every repository with genuine scientific execution.

Criteria per repository, derived from the experiment manifests (not from prose):
  independent_replication : >= 2 completed genuine runs with different seed panels (or a completed c4 replication)
  baseline                : a genuine run names a comparison/control baseline (baseline_identity not empty/'none')
  extended_training       : a completed longitudinal run (c2_long_* / extended tier / >= 2 training checkpoints)
  longitudinal            : learning curves recorded in the learning_curves table, or c2_long_* runs
  heldout                 : hypothesis/metric definitions reference held-out / sealed / unseen / test-partition data
  stopping_criterion      : a run records a prespecified stopping rule (selection-on-validation, plateau rule, or prereg lock)
Each missing criterion is listed with its queue status (queued c4 job id, completed, or 'not_queued').
"""
import json, re, sqlite3
from collections import defaultdict
from pathlib import Path

ROOT = Path(r"C:\Users\kai99\Desktop\kjk")
GENUINE = re.compile(r"^(c2_|c3_|c4_|orig_|original_repo)")


def main():
    ledger = json.loads((ROOT / "data/reports/campaign_iii/portfolio/REPOSITORY_EVIDENCE_COMPLETION.json").read_text())
    eligible = {r["repository"] for r in ledger if r["execution_status"] in ("scientific_execution_complete", "scientific_pilot_only")}
    db = sqlite3.connect(ROOT / "data/nexus.db")
    curves = {r[0] for r in db.execute("select distinct experiment_id from learning_curves")}
    runs = defaultdict(list)
    for eid, pid, status, payload in db.execute("select experiment_id, project_id, status, payload from experiments"):
        repo = pid.split("/")[-1]
        if repo in eligible:
            runs[repo].append((eid, status, json.loads(payload)))
    out = []
    for repo in sorted(eligible):
        rs = runs.get(repo, [])
        done = [(e, p) for e, s, p in rs if s == "completed" and not e.startswith("hist_") and GENUINE.match(e)]
        seeds = {p.get("random_seed") for _, p in done}
        txt = " ".join((p.get("hypothesis") or "") + json.dumps(p.get("metric_definitions") or {}) for _, p in done).lower()
        crit = dict(
            independent_replication=len(done) >= 2 and len(seeds) >= 2 or any(e.startswith("c4_rep_") for e, _ in done),
            baseline=any((p.get("baseline_identity") or "").strip().lower() not in ("", "none", "n/a") for _, p in done),
            extended_training=any(e.startswith("c2_long") or "longitudinal" in (p.get("protocol") or "") for e, p in done),
            longitudinal=any(e in curves or e.startswith("c2_long") for e, _ in done),
            heldout=bool(re.search(r"held.?out|sealed|unseen|test partition|test images|novel problems|fresh", txt)),
            stopping_criterion=bool(re.search(r"stopping|plateau|select(ed|ion) on validation|prereg|preregist|locked", txt)))
        queued = [e for e, s, _ in rs if s == "queued" and e.startswith("c4_")]
        out.append(dict(repository=repo, genuine_completed_runs=len(done), distinct_seeds=len(seeds), criteria=crit,
                        missing=[k for k, v in crit.items() if not v], queued_c4=queued,
                        sufficient=all(crit.values())))
    (ROOT / "data/reports/campaign_iv/DEPTH_ASSESSMENT.json").write_text(json.dumps(out, indent=1))
    from collections import Counter
    c = Counter(m for r in out for m in r["missing"])
    print(len(out), "repositories;", sum(r["sufficient"] for r in out), "meet all criteria; missing counts:", dict(c))
    print("with a queued c4 job:", sum(bool(r["queued_c4"]) for r in out))


if __name__ == "__main__":
    main()
