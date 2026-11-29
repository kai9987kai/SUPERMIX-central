"""Campaign III study S1: does expert specialisation survive without privileged domain markers?

Crossed design, one seed per job (all arms share train/test draws, optimizer and 800 updates):
  routing  : dense replay | true-domain prototypes | k-means prototypes (unsupervised) | learned soft gate
  markers  : intact | removed (marker coordinates replaced by pure noise in train AND test)
Primary   : accuracy on an unseen generator panel (independent seed, perturbed decision thresholds),
            markers removed, learned routing minus dense replay.
Diagnostics: route/domain normalised mutual information (does routing discover the domains?).
Train/val/test are generated from disjoint seeds; the unseen-generator panel is only scored once.
"""
import argparse
import json
import time
from pathlib import Path

import torch
from torch import nn


def make_dataset(seed, n_per_domain, markers=True, thresholds=None):
    g = torch.Generator().manual_seed(seed)
    t = thresholds or dict(a=(-0.6, 0.0, 0.6), b=(-1.0, 0.0, 1.0), c=(-1.2, 0.0, 1.2))
    xs, ys, ds = [], [], []
    for dom in range(4):
        x = torch.randn(n_per_domain, 16, generator=g)
        if markers:
            dom_vec = torch.zeros(n_per_domain, 4)
            dom_vec[:, dom] = 1.5
            x[:, 12:16] = dom_vec + 0.25 * torch.randn(n_per_domain, 4, generator=g)
        if dom == 0:
            y = (x[:, 0] * x[:, 1] > 0).long() * 2 + (x[:, 2] * x[:, 3] > 0).long()
        elif dom == 1:
            s = torch.sin(2.5 * x[:, 0] + x[:, 1]) + torch.cos(2.5 * x[:, 2])
            y = torch.bucketize(s, torch.tensor(t["a"]))
        elif dom == 2:
            s = 1.8 * x[:, 4] - 1.5 * x[:, 5] + 0.9 * (x[:, 6] ** 2 - 1.0)
            y = torch.bucketize(s, torch.tensor(t["b"]))
        else:
            s = (x[:, 1:8] - x[:, 0:7]).sum(dim=1)
            y = torch.bucketize(s, torch.tensor(t["c"]))
        xs.append(x); ys.append(y); ds.append(torch.full((n_per_domain,), dom, dtype=torch.long))
    return torch.cat(xs), torch.cat(ys), torch.cat(ds)


def nmi(a, b, k=4):
    joint = torch.zeros(k, k)
    for i, j in zip(a.tolist(), b.tolist()):
        joint[i, j] += 1
    p = joint / joint.sum()
    pa, pb = p.sum(1, keepdim=True), p.sum(0, keepdim=True)
    mask = p > 0
    mi = (p[mask] * (p[mask] / (pa @ pb)[mask]).log()).sum()
    ha = -(pa[pa > 0] * pa[pa > 0].log()).sum()
    hb = -(pb[pb > 0] * pb[pb > 0].log()).sum()
    return float(mi / max(float((ha * hb).sqrt()), 1e-9))


def kmeans(x, k, seed, iters=25):
    g = torch.Generator().manual_seed(seed)
    c = x[torch.randperm(len(x), generator=g)[:k]].clone()
    for _ in range(iters):
        a = torch.cdist(x, c).argmin(1)
        for j in range(k):
            if (a == j).any():
                c[j] = x[a == j].mean(0)
    return c


def experiment(seed, arm, markers):
    torch.manual_seed(seed)
    train, labels, domains = make_dataset(seed + 10, 120, markers)
    test, answers, test_dom = make_dataset(seed + 9000, 80, markers)
    unseen, unseen_y, unseen_dom = make_dataset(seed + 55000, 80, markers,
                                                dict(a=(-0.4, 0.1, 0.7), b=(-0.8, 0.2, 1.1), c=(-1.0, 0.1, 1.4)))
    replay = torch.randperm(240, generator=torch.Generator().manual_seed(seed + 777))[:48]
    bank = nn.ModuleList([nn.Sequential(nn.Linear(16, 24), nn.GELU(), nn.Linear(24, 4)) for _ in range(4)])
    gate = nn.Linear(16, 4)
    dense = nn.Sequential(nn.Linear(16, 116), nn.GELU(), nn.Linear(116, 4))
    if arm == "dense":
        params = list(dense.parameters())
    elif arm == "learned_gate":
        params = list(bank.parameters()) + list(gate.parameters())
    else:
        params = list(bank.parameters())
    opt = torch.optim.AdamW(params, lr=0.008, weight_decay=0.02)
    prototypes = torch.zeros(4, 16 if arm == "kmeans" else 4)

    def routes(x):
        if arm == "true_proto":
            return torch.cdist(x[:, 12:], prototypes).argmin(1)
        if arm == "kmeans":
            return torch.cdist(x, prototypes).argmin(1)
        return gate(x).argmax(1)

    def predict(x, train_mode=False):
        if arm == "dense":
            return dense(x)
        if arm == "learned_gate":
            w = torch.softmax(gate(x), dim=1)
            outs = torch.stack([e(x) for e in bank], 1)
            if train_mode:
                return (w[:, :, None] * outs).sum(1)
            return outs[torch.arange(len(x)), w.argmax(1)]  # top-1 dispatch at evaluation
        r = routes(x)
        logits = x.new_zeros(len(x), 4)
        for i, e in enumerate(bank):
            m = r == i
            if m.any():
                logits[m] = e(x[m])
        return logits

    begin = time.perf_counter()
    curve = []
    seen = torch.zeros(0, dtype=torch.long)
    for phase, idx in enumerate([torch.arange(240), torch.cat([torch.arange(240, 480), replay])]):
        x, y = train[idx], labels[idx]
        seen = torch.cat([seen, idx])
        if arm == "true_proto":
            for d in domains[idx].unique():
                prototypes[d] = x[domains[idx] == d, 12:].mean(0)
        elif arm == "kmeans":
            prototypes = kmeans(train[seen], 4, seed + phase)
        for step in range(400):
            opt.zero_grad()
            loss = nn.functional.cross_entropy(predict(x, True), y)
            loss.backward()
            opt.step()
            if step % 50 == 49:
                curve.append(dict(update=phase * 400 + step + 1, loss=loss.item()))
    elapsed = time.perf_counter() - begin
    out = {}
    with torch.no_grad():
        for name, (xx, yy, dd) in dict(test=(test, answers, test_dom), unseen=(unseen, unseen_y, unseen_dom)).items():
            correct = predict(xx).argmax(1) == yy
            row = dict(accuracy=correct.float().mean().item(),
                       old_domain_accuracy=correct[dd < 2].float().mean().item(),
                       new_domain_accuracy=correct[dd >= 2].float().mean().item())
            if arm != "dense":
                row["route_domain_nmi"] = nmi(routes(xx), dd)
            out[name] = row
    return dict(seed=seed, arm=arm, markers="intact" if markers else "removed", updates=800,
                parameters=sum(p.numel() for p in params), train_seconds=elapsed, outcomes=out, curve=curve)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--seed", required=True, type=int)
    p.add_argument("--output", required=True, type=Path)
    a = p.parse_args()
    torch.set_num_threads(1)
    arms = ["dense", "true_proto", "kmeans", "learned_gate"]
    if a.seed % 2:
        arms.reverse()
    rows = [experiment(a.seed, arm, m) for m in (True, False) for arm in arms]
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(rows, indent=2))
    print(json.dumps({"steps": sum(r["updates"] for r in rows), "native_counter": "optimizer_updates"}))
