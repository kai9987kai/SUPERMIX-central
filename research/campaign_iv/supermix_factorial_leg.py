"""Campaign IV/V: SUPERMIX v89 x v93 architecture/data factorial, one budgeted training leg per worker job.

Arms (all warm-started from output/v89_corpus/v89_corpus.pt, 8,000 steps, v93's optimisation schedule: lr 3e-4,
new-parameter lr x10, OneCycle, 16 rows/step, dev 0.3 %, test 1 %, accuracy selection on 205 problems, same default seed):
  A  v89 architecture  x  v89 corpus            (training-exposure control)
  B  v89 architecture  x  v93 mix (+vocab ext)  (data-only)
  C  v93 architecture  x  v89 corpus            (architecture-only: +1 layer, spare/born experts, CNS hemispheres, neurogenesis)
  D  v93 architecture  x  v93 mix               (full combination, rerun under identical leg conditions)
Only the architecture flags and the corpus differ. eval_every 500 (all arms) bounds work lost at a window boundary.

Each leg runs the native trainer (cwd = the user's clean Supermix checkout; outputs go OUTSIDE it, to --out/<arm>) for at
most the remaining authorised compute of the day (daily_compute.json, 8 h cap, minus a margin). If the arm has a recovery
checkpoint, the leg resumes through the trainer's own path (train_supervised.resume_arguments: --init_from partial.pt
--start_step N; same OneCycle curve). When the budget ends first, the leg stops the trainer, records the step reached
and queues the next leg (c4_fact_<arm>_legN+1). Work since the last recovery checkpoint (< 500 steps) is lost and logged.
Journal: --out/<arm>/legs.jsonl.  --pilot N runs N steps (throughput / resume verification only, never mixed with arms).
"""
import argparse, json, subprocess, sys, time
from pathlib import Path

ROOT = Path(r"C:\Users\kai99\Desktop\kjk")
SUPERMIX = Path(r"C:\Users\kai99\Desktop\New folder (9)\Supermix")
COMMON = ["--extend_vocab", "--max_new_tokens_vocab", "4000",  # all arms load v89's own vocabulary (A/C failed without it)
          "--lr", "0.0003", "--new_param_lr_mult", "10", "--eval_every", "250", "--accuracy_every", "1000",
          "--dev_fraction", "0.003", "--test_fraction", "0.01", "--ablation_rows", "4000",
          "--hidden_size", "320", "--n_layers", "5", "--n_heads", "8", "--n_kv_heads", "2", "--n_routed_experts", "64",
          "--init_from", "output/v89_corpus/v89_corpus.pt", "--min_response_characters", "1", "--digit_tokens",
          "--sequence_length", "128", "--max_vocab", "16384", "--turn_aligned_packing", "--checkpoint_every_improvement",
          "--probe_max_new_tokens", "112", "--select_on", "accuracy", "--accuracy_problems", "205", "--torch_threads", "8"]
V93_ARCH = ["--grow_every", "1000", "--moe_spare_experts", "8", "--grow_layers", "1", "--cns_core",
            "--cns_graph", "datasets/v93_malecns/malecns_hemispheres_384.npz", "--cns_wiring", "connectome", "--cns_nodes", "832",
            "--cns_spare_nodes", "64", "--cns_steps", "2", "--cns_temporal", "--cns_after_layer", "2", "--cns_read_layers", "0", "1", "2",
            "--cns_write_layers", "2", "3", "4", "--cns_to_thinking", "--grow_modules", "6", "--grow_edges", "32", "--grow_taps", "6",
            "--grow_experts", "--prune_threshold", "0.0001", "--witness_rows", "8"]
V89_DATA = ["--corpus_jsonl", "datasets/v89/v89_combined.jsonl"]
V93_DATA = ["--corpus_jsonl", "datasets/v93/v93_train_mix.jsonl"]
ARMS = {"A": [], "B": V93_DATA, "C": V93_ARCH, "D": V93_ARCH + V93_DATA}


MILESTONES = (250, 500, 1000, 2000, 4000, 8000)
ALLOC = ROOT / "data/control/allocation.json"          # {"total_hours": 8, "factorial_hours": 4}
CAT = ROOT / "data/daily_compute_categories.json"      # {"YYYY-MM-DD": {"factorial": s, ...}}


def factorial_budget(store_queue_nonfactorial: int):
    """Seconds this leg may use: factorial share minus factorial use today; borrows unused portfolio time only when no
    non-factorial job is waiting. Never exceeds the aggregate remaining budget."""
    alloc = {"total_hours": 8.0, "factorial_hours": 4.0}
    try: alloc.update(json.loads(ALLOC.read_text()))
    except (OSError, ValueError): pass
    try: fused = float(json.loads(CAT.read_text()).get(time.strftime("%Y-%m-%d"), {}).get("factorial", 0))
    except (OSError, ValueError): fused = 0.0
    total_left = remaining_budget(alloc["total_hours"])
    share_left = alloc["factorial_hours"] * 3600 - fused
    return min(total_left, total_left if store_queue_nonfactorial == 0 else share_left)


def add_category(seconds, cat="factorial"):
    try: d = json.loads(CAT.read_text())
    except (OSError, ValueError): d = {}
    day = d.setdefault(time.strftime("%Y-%m-%d"), {}); day[cat] = day.get(cat, 0) + seconds
    CAT.write_text(json.dumps(d, indent=1))


def remaining_budget(cap_h=8.0, margin_s=600):
    try:
        used = float(json.loads((ROOT / "data/daily_compute.json").read_text()).get(time.strftime("%Y-%m-%d"), 0))
    except (OSError, ValueError):
        used = 0.0
    return cap_h * 3600 - used - margin_s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", choices=list(ARMS), required=True); ap.add_argument("--leg", type=int, default=1)
    ap.add_argument("--steps", type=int, default=8000); ap.add_argument("--pilot", type=int, default=0)
    ap.add_argument("--out", type=Path, default=ROOT / "data/workspaces/c4_factorial"); ap.add_argument("--max_seconds", type=float, default=0)
    a = ap.parse_args()
    sys.path.insert(0, str(SUPERMIX / "source"))
    import train_supervised as TS
    rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=SUPERMIX, text=True).strip()
    if subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=no"], cwd=SUPERMIX, text=True).strip():
        raise SystemExit("Supermix checkout has tracked modifications; refusing to train")
    name = f"fact_{a.arm}" + (f"_pilot{a.pilot}" if a.pilot else "")
    odir = (a.out / name).resolve(); odir.mkdir(parents=True, exist_ok=True)
    steps = a.pilot or a.steps
    args = ["--run_name", name, "--output_dir", str(odir), "--steps", str(steps)] + COMMON + ARMS[a.arm]
    if a.pilot:
        args = [x if x != "500" else "50" for x in args]  # pilot: one dev eval at step 50 (eval every 10 made dev eval dominate)
    ck = TS.recovery_checkpoint(args); start = 0
    if ck is not None:
        start = TS.reached_step(ck) or 0
        if start >= steps:
            print(json.dumps({"steps": 0, "native_counter": "supermix_optimizer_steps", "note": "arm already complete"})); return
        args = TS.resume_arguments(args, ck, start)
    from nexus_research.config import NexusConfig
    from nexus_research.storage import NexusStore
    from nexus_research.schemas import ExperimentStatus
    store = NexusStore(NexusConfig.load(ROOT / "nexus.yaml"))
    waiting = [e for e in store.list_experiments(status=ExperimentStatus.QUEUED.value) if not e.experiment_id.startswith("c4_fact_")]
    budget = a.max_seconds or factorial_budget(len(waiting))
    if budget < 1800:
        raise SystemExit(f"insufficient factorial compute left today ({budget:.0f} s); leg not started")
    milestone = next((m for m in MILESTONES if m > start), steps) if not a.pilot else steps
    log_path = odir / f"leg{a.leg}.log"; log = open(log_path, "w", encoding="utf-8")
    t0 = time.perf_counter()
    proc = subprocess.Popen([sys.executable, "source/train_mimomix_generalisation.py", *args], cwd=SUPERMIX, stdout=log, stderr=subprocess.STDOUT)
    outcome, rc, evals, last_eval_t, safety = "completed", None, [], None, 900
    import re as _re
    while True:
        try:
            rc = proc.wait(timeout=20); break
        except subprocess.TimeoutExpired:
            pass
        txt = log_path.read_text(encoding="utf-8", errors="ignore")
        found = [int(m) for m in _re.findall(r"^step\s+(\d+)/", txt, _re.M)]
        if found and (not evals or found[-1] != evals[-1][0]):
            now = time.perf_counter() - t0; evals.append((found[-1], now))
            interval = (evals[-1][1] - evals[-2][1]) if len(evals) > 1 else now
            time.sleep(30)  # let the checkpoint written at this eval finish
            ckp = TS.recovery_checkpoint(args); at = TS.reached_step(ckp) if ckp else None
            if found[-1] >= milestone and at == found[-1]:
                outcome = "milestone_reached"
            elif budget - (time.perf_counter() - t0) < interval + safety and at == found[-1]:
                outcome = "budget_window_ended"
            if outcome != "completed":
                proc.terminate()
                try: proc.wait(120)
                except subprocess.TimeoutExpired: proc.kill()
                break
        if time.perf_counter() - t0 > budget + safety:  # hard stop: no safe point reached in time
            proc.terminate()
            try: proc.wait(120)
            except subprocess.TimeoutExpired: proc.kill()
            outcome = "budget_hard_stop"; break
    wall = time.perf_counter() - t0
    ck2 = TS.recovery_checkpoint(args); reached = TS.reached_step(ck2) if ck2 else None
    if outcome == "completed" and rc not in (0, None): outcome = f"trainer_exit_{rc}"
    if not a.pilot: add_category(wall)
    rec = dict(arm=a.arm, leg=a.leg, pilot=a.pilot, supermix_revision=rev, start_step=start, reached_step=reached, target_steps=steps,
               milestone=milestone, eval_points=evals, wall_seconds=wall, outcome=outcome, budget_seconds=budget, args=args, time=time.strftime("%Y-%m-%dT%H:%M:%S"),
               final_checkpoint=str(odir / f"{name}.pt") if (odir / f"{name}.pt").exists() and outcome == "completed" else None)
    with open(odir / "legs.jsonl", "a", encoding="utf-8") as f: f.write(json.dumps(rec) + "\n")
    if outcome in ("budget_window_ended", "milestone_reached", "budget_hard_stop") and not a.pilot and (reached or 0) < steps:
        # continuation goes to the BACK of the queue, so other arms and portfolio research interleave (round-robin at milestones)
        me = next(e for e in store.list_experiments() if e.experiment_id == f"c4_fact_{a.arm}_leg{a.leg}")
        nxt = me.model_copy(deep=True)
        nxt.experiment_id = f"c4_fact_{a.arm}_leg{a.leg + 1}"
        cli = list(me.training_config["cli_args"]); cli[cli.index("--leg") + 1] = str(a.leg + 1)
        if "--max_seconds" in cli:  # a one-off budget override never carries into the next leg
            i = cli.index("--max_seconds"); del cli[i:i + 2]
        nxt.training_config["cli_args"] = cli
        nxt.status = ExperimentStatus.QUEUED
        from datetime import datetime, timezone
        nxt.start_timestamp = datetime.now(timezone.utc).isoformat()  # back of the queue (worker runs oldest first)
        store.upsert_experiment(nxt)
    print(json.dumps({"steps": max(0, (reached or start) - start), "native_counter": "supermix_optimizer_steps", "outcome": outcome}))
    if outcome.startswith("trainer_exit"):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
