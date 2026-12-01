"""Campaign IV: retention-vs-plasticity Pareto frontier for SONAPSE memory protection.

Same substrate, update rule, pruning, data and budget as campaign_iii/protection_families.py (8 tasks x 200 updates,
4 independent task families). This file only adds a parameter grid over three mechanisms and their combinations:
  soft   : importance-weighted quadratic anchor (EWC-style), lambda in LAMBDAS
  hard   : cumulative top-importance mask, lock fraction per task in LOCKS
  replay : with probability p an update uses a uniformly drawn earlier task's input/target (experience replay;
           no extra updates, so the budget stays 1600)
  combos : soft+replay, hard+replay at mid settings
Per run: retention = mean old-task final MSE (lower better), plasticity = mean just-after-learning MSE (lower better).
"""
import argparse, json
from pathlib import Path
import numpy as np

TASKS, PER_TASK, N = 8, 200, 64
LAMBDAS = (0.5, 1, 2, 4, 8, 16, 40, 100)
LOCKS = (0.02, 0.04, 0.06, 0.09)
REPLAYS = (0.1, 0.25, 0.5)


def targets_for(family, inputs, rng):
    out = []
    for i, x in enumerate(inputs):
        if family == "roll":
            out.append(np.roll(x, 4 * i + 5))
        elif family == "perm":
            out.append(x[rng.permutation(N)])
        elif family == "xor":
            out.append(np.logical_xor(x > 0.5, rng.random(N) > 0.5).astype(float))
        else:
            out.append((rng.normal(size=(N, N)) @ (x - 0.5) > 0).astype(float))
    return out


def evaluate(w, test, targets):
    pred = 1 / (1 + np.exp(-np.clip(test @ w.T, -30, 30)))
    return np.mean((pred - np.array(targets)[:, None, :]) ** 2, axis=(1, 2))


def run(seed, family, lam=0.0, lock=0.0, replay=0.0):
    rng = np.random.default_rng(seed)
    w = rng.normal(0, 0.12, (N, N)); np.fill_diagonal(w, 0)
    cue = rng.random(N) > 0.70
    inputs = [np.where(rng.random(N) < 0.25, cue, rng.random(N) > 0.68).astype(float) for _ in range(TASKS)]
    targets = targets_for(family, inputs, np.random.default_rng(seed + 31337))
    noise = np.random.default_rng(seed + 1000000).normal(0, 0.35, (TASKS, 32, N))
    test = np.clip(np.array(inputs)[:, None, :] + noise, 0, 1)
    rrng = np.random.default_rng(seed + 777)
    importance = np.zeros_like(w); locked = np.zeros_like(w, dtype=bool)
    anchor, omega = w.copy(), np.zeros_like(w)
    dend = np.zeros(N); edges = ~np.eye(N, dtype=bool)
    just_after = []
    for step in range(1, TASKS * PER_TASK + 1):
        phase = (step - 1) // PER_TASK
        t = int(rrng.integers(phase)) if phase and replay and rrng.random() < replay else phase
        x = inputs[t]
        drive = w @ x
        dend = 0.75 * dend + 0.25 * np.tanh(drive)
        error = targets[t] - 1 / (1 + np.exp(-np.clip(drive + 0.35 * dend, -30, 30)))
        grad = np.outer(error, x)
        importance = 0.992 * importance + 0.008 * np.abs(grad * (np.abs(w) + 0.05))
        update = grad - 0.004 * w
        if lam:
            update = update - lam * omega * (w - anchor)
        w += 0.022 * update * (edges & ~locked)
        np.clip(w, -1.8, 1.8, out=w)
        if step % 40 == 0:
            w[(np.abs(w) <= np.percentile(np.abs(w[edges]), 20)) & ~locked & (omega == 0)] = 0
        if step % PER_TASK == 0:
            just_after.append(float(evaluate(w, test, targets)[phase]))
            if phase < TASKS - 1:
                if lock:
                    free = np.flatnonzero(edges & ~locked)
                    k = round(lock * edges.sum())
                    locked.flat[free[np.argsort(importance.flat[free])[-k:]]] = True
                if lam:
                    omega = omega + importance / max(importance.max(), 1e-12)
                    anchor = w.copy()
    final = evaluate(w, test, targets)
    return dict(seed=seed, family=family, lam=lam, lock=lock, replay=replay, retention_old_mse=float(final[:-1].mean()),
                plasticity_mse=float(np.mean(just_after)), last_mse=float(final[-1]),
                mean_forgetting=float(np.mean([final[i] - just_after[i] for i in range(TASKS - 1)])), final_mse=final.tolist())


def grid():
    yield dict()
    for l in LAMBDAS: yield dict(lam=l)
    for k in LOCKS: yield dict(lock=k)
    for r in REPLAYS: yield dict(replay=r)
    for r in REPLAYS:
        yield dict(lam=4, replay=r); yield dict(lock=0.04, replay=r)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--seed", type=int, required=True); p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    rows = [run(a.seed, fam, **g) for fam in ("roll", "perm", "xor", "proj") for g in grid()]
    a.output.parent.mkdir(parents=True, exist_ok=True); a.output.write_text(json.dumps(rows))
    print(json.dumps({"steps": len(rows) * TASKS * PER_TASK, "native_counter": "plasticity_updates"}))
