"""Campaign IV: memory protection on real continual-learning data (sklearn's bundled UCI handwritten digits, 1797 images,
no download). Two standard protocols:
  split    : 5 sequential tasks {0,1},{2,3},...,{8,9}; class-incremental single 10-way head (the hard setting).
  permuted : 5 tasks, each a fixed random pixel permutation of all 10 classes (domain-incremental).
Model: 64-128-10 MLP, plain SGD lr 0.05, batch 32, 3 epochs per task, held-out 30% test split per class (stratified).
Mechanisms, mirroring the SONAPSE rule (importance = running |grad * (|w|+0.05)|):
  none | soft lam (importance-weighted quadratic anchor) | hard lock fraction (top-importance edges frozen per task)
  | replay p (each batch, fraction p replaced by a buffer of 20 stored examples per seen class) | soft+replay
Metrics: final mean accuracy over all tasks (retention+plasticity), mean old-task accuracy, accuracy on each task
just after learning it (plasticity), and average forgetting.
"""
import argparse, json
from pathlib import Path
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

ARMS = [dict(), *[dict(lam=l) for l in (1, 10, 100, 1000)], *[dict(lock=k) for k in (0.05, 0.1, 0.2)],
        *[dict(replay=p) for p in (0.1, 0.25, 0.5)], dict(lam=100, replay=0.25)]


def softmax(z):
    z = z - z.max(1, keepdims=True); e = np.exp(z); return e / e.sum(1, keepdims=True)


def run(seed, protocol, lam=0.0, lock=0.0, replay=0.0, epochs=3):
    X, y = load_digits(return_X_y=True); X = X / 16.0
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, stratify=y, random_state=seed)
    rng = np.random.default_rng(seed)
    if protocol == "split":
        tasks = [((np.isin(ytr, c)), (np.isin(yte, c))) for c in ([0, 1], [2, 3], [4, 5], [6, 7], [8, 9])]
        data = [(Xtr[a], ytr[a], Xte[b], yte[b]) for a, b in tasks]
    else:
        perms = [np.arange(64)] + [rng.permutation(64) for _ in range(4)]
        data = [(Xtr[:, p], ytr, Xte[:, p], yte) for p in perms]
    W1 = rng.normal(0, 0.1, (64, 128)); b1 = np.zeros(128); W2 = rng.normal(0, 0.1, (128, 10)); b2 = np.zeros(10)
    P = [W1, b1, W2, b2]
    imp = [np.zeros_like(p) for p in P]; omega = [np.zeros_like(p) for p in P]; anchor = [p.copy() for p in P]
    locked = [np.zeros_like(p, dtype=bool) for p in P]
    buf_x, buf_y = [], []
    acc = lambda Xs, ys: float((softmax(np.maximum(Xs @ P[0] + P[1], 0) @ P[2] + P[3]).argmax(1) == ys).mean())
    after, updates = [], 0
    for t, (xt, yt, _, _) in enumerate(data):
        for _ in range(epochs):
            order = rng.permutation(len(xt))
            for i in range(0, len(order), 32):
                xb, yb = xt[order[i:i + 32]], yt[order[i:i + 32]]
                if replay and buf_x:
                    m = rng.random(len(xb)) < replay
                    if m.any():
                        j = rng.integers(len(buf_x), size=int(m.sum()))
                        xb = xb.copy(); yb = yb.copy(); xb[m] = np.array(buf_x)[j]; yb[m] = np.array(buf_y)[j]
                h = np.maximum(xb @ P[0] + P[1], 0); pr = softmax(h @ P[2] + P[3])
                pr[np.arange(len(yb)), yb] -= 1; pr /= len(yb)
                gW2 = h.T @ pr; gb2 = pr.sum(0); dh = (pr @ P[2].T) * (h > 0)
                G = [xb.T @ dh, dh.sum(0), gW2, gb2]
                for k in range(4):
                    imp[k] = 0.99 * imp[k] + 0.01 * np.abs(G[k] * (np.abs(P[k]) + 0.05))
                    g = G[k] + (lam * omega[k] * (P[k] - anchor[k]) if lam else 0)
                    P[k] -= 0.05 * g * ~locked[k]
                updates += 1
        after.append(acc(data[t][2], data[t][3]))
        if lam:
            for k in range(4):
                omega[k] = omega[k] + imp[k] / max(imp[k].max(), 1e-12); anchor[k] = P[k].copy()
        if lock:
            for k in (0, 2):
                free = np.flatnonzero(~locked[k]); n = round(lock * locked[k].size)
                locked[k].flat[free[np.argsort(imp[k].flat[free])[-n:]]] = True
        if replay:
            for c in np.unique(yt):
                idx = rng.choice(np.flatnonzero(yt == c), 20, replace=False)
                buf_x += list(xt[idx]); buf_y += list(yt[idx])
    final = [acc(d[2], d[3]) for d in data]
    return dict(seed=seed, protocol=protocol, lam=lam, lock=lock, replay=replay, updates=updates, final_acc=final,
                mean_final_acc=float(np.mean(final)), old_acc=float(np.mean(final[:-1])), plasticity_acc=float(np.mean(after)),
                just_after=after, forgetting=float(np.mean([after[i] - final[i] for i in range(len(final) - 1)])))


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--seed", type=int, required=True); p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    rows = [run(a.seed, proto, **arm) for proto in ("split", "permuted") for arm in ARMS]
    a.output.parent.mkdir(parents=True, exist_ok=True); a.output.write_text(json.dumps(rows))
    print(json.dumps({"steps": sum(r["updates"] for r in rows), "native_counter": "sgd_updates"}))
