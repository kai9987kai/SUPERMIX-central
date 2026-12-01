"""Campaign IV §5: EnviroGen ecosystem simulator, using only its own run_scenario/run_batch API (no learning endpoint).

A. Reproducibility: identical seed twice -> identical final metrics.
B. Seed replication: the three shipped example scenarios on 20 seeds each; do their named regimes (stable / boom-bust
   collapse / trait selection) hold across seeds, or only on the shipped seed?
C. dt convergence: final metrics at dt in {1, 0.5, 0.25} with steps scaled to the same simulated horizon (300 time units);
   convergence = metric difference shrinking as dt halves.
D. Sensitivity sweep: plant_growth_rate x bot_count grid (10 seeds per cell) -> survival / population at the horizon;
   locates the collapse boundary.
E. Long horizon: stable_ecosystem to 3000 time units (10x) -- does "stable" persist?
"""
import argparse, json, statistics as st, sys, time
from dataclasses import replace
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--repo", type=Path, required=True); ap.add_argument("--output", type=Path, required=True)
    a = ap.parse_args(); sys.path.insert(0, str(a.repo / "src"))
    from envirogen.experiments import example_scenarios, run_scenario, run_batch
    ex = example_scenarios(); out = {}
    t0 = time.perf_counter()
    r1 = run_scenario(ex["stable_ecosystem"])[-1]; r2 = run_scenario(ex["stable_ecosystem"])[-1]
    out["reproducible"] = r1 == r2; out["final_metrics_keys"] = sorted(r1)
    num = [k for k, v in r1.items() if isinstance(v, (int, float)) and not isinstance(v, bool) and k != "seed"]
    out["seed_replication"] = {}
    for name, cfg in ex.items():
        rows = run_batch(cfg, seeds=range(1000, 1020))
        shipped = run_scenario(cfg)[-1]
        out["seed_replication"][name] = dict(shipped_seed={k: shipped[k] for k in num if k in shipped},
                                             mean={k: st.fmean(r[k] for r in rows) for k in num if k in rows[0]},
                                             sd={k: st.pstdev([r[k] for r in rows]) for k in num if k in rows[0]},
                                             rows=rows)
    out["dt_convergence"] = []
    for dt in (1.0, 0.5, 0.25):
        cfg = replace(ex["stable_ecosystem"], steps=int(300 / dt))
        rows = [run_scenario(replace(cfg, seed=s), dt=dt)[-1] for s in range(1000, 1010)]
        out["dt_convergence"].append(dict(dt=dt, steps=cfg.steps, mean={k: st.fmean(r[k] for r in rows) for k in num if k in rows[0]}))
    grid = {"plant_growth_rate": [0.2, 0.35, 0.6, 1.0, 1.4], "bot_count": [10, 20, 40, 60]}
    rows = run_batch(replace(ex["stable_ecosystem"], steps=300), seeds=range(2000, 2010), parameter_grid=grid)
    cells = {}
    for r in rows: cells.setdefault((r["plant_growth_rate"], r["bot_count"]), []).append(r)
    out["sweep"] = [dict(plant_growth_rate=k[0], bot_count=k[1], mean={m: st.fmean(x[m] for x in v) for m in num if m in v[0]}) for k, v in cells.items()]
    long = [run_scenario(replace(ex["stable_ecosystem"], seed=s, steps=3000)) for s in range(3000, 3005)]
    out["long_horizon"] = [dict(seed=3000 + i, trajectory=[{k: row[k] for k in num if k in row} for row in L[::100]]) for i, L in enumerate(long)]
    out["seconds"] = time.perf_counter() - t0
    a.output.parent.mkdir(parents=True, exist_ok=True); a.output.write_text(json.dumps(out, indent=1, default=str))
    print(json.dumps({"reproducible": out["reproducible"], "metrics": num, "seconds": out["seconds"]}))


if __name__ == "__main__":
    main()
