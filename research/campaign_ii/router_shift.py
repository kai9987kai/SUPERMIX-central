"""Paired clean and shifted context replication using the original four-domain generator."""
import argparse
import json
import time
from pathlib import Path
from typing import Tuple

import torch
from torch import nn


def make_heterogeneous_dataset(seed_val: int, n_per_domain: int = 160) -> Tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    g = torch.Generator().manual_seed(seed_val)
    xs, ys, ds = [], [], []
    for dom in range(4):
        x = torch.randn(n_per_domain, 16, generator=g)
        dom_vec = torch.zeros(n_per_domain, 4)
        dom_vec[:, dom] = 1.5
        x[:, 12:16] = dom_vec + 0.25 * torch.randn(n_per_domain, 4, generator=g)
        if dom == 0:
            y = ((x[:, 0] * x[:, 1] > 0).long() * 2 + (x[:, 2] * x[:, 3] > 0).long())
        elif dom == 1:
            s = torch.sin(2.5 * x[:, 0] + x[:, 1]) + torch.cos(2.5 * x[:, 2])
            y = torch.bucketize(s, torch.tensor([-0.6, 0.0, 0.6]))
        elif dom == 2:
            s = 1.8 * x[:, 4] - 1.5 * x[:, 5] + 0.9 * (x[:, 6] ** 2 - 1.0)
            y = torch.bucketize(s, torch.tensor([-1.0, 0.0, 1.0]))
        else:
            diff = (x[:, 1:8] - x[:, 0:7]).sum(dim=1)
            y = torch.bucketize(diff, torch.tensor([-1.2, 0.0, 1.2]))
        xs.append(x); ys.append(y); ds.append(torch.full((n_per_domain,), dom, dtype=torch.long))
    return torch.cat(xs, dim=0), torch.cat(ys, dim=0), torch.cat(ds, dim=0)


def experiment(seed, arm):
    torch.manual_seed(seed)
    train, labels, domains = make_heterogeneous_dataset(seed + 10, 120)
    test, answers, test_domains = make_heterogeneous_dataset(seed + 9000, 80)
    generator = torch.Generator().manual_seed(seed + 777)
    replay = torch.randperm(240, generator=generator)[:48]
    bank = nn.ModuleList([nn.Sequential(nn.Linear(16, 24), nn.GELU(), nn.Linear(24, 4)) for _ in range(4)])
    dense = nn.Sequential(nn.Linear(16, 116), nn.GELU(), nn.Linear(116, 4))
    model = dense if arm == "dense" else bank
    opt = torch.optim.AdamW(model.parameters(), lr=0.008, weight_decay=0.02)
    prototypes = torch.zeros(4, 4)

    def predict(x):
        if arm == "dense":
            return dense(x)
        routes = torch.cdist(x[:, 12:], prototypes).argmin(dim=1)
        logits = x.new_zeros(len(x), 4)
        for index, expert in enumerate(bank):
            mask = routes == index
            if mask.any():
                logits[mask] = expert(x[mask])
        return logits

    begin = time.perf_counter()
    for phase, indices in enumerate([torch.arange(240), torch.cat([torch.arange(240, 480), replay])]):
        x, y = train[indices], labels[indices]
        for domain in domains[indices].unique():
            prototypes[domain] = x[domains[indices] == domain, 12:].mean(0)
        for _ in range(400):
            opt.zero_grad()
            nn.functional.cross_entropy(predict(x), y).backward()
            opt.step()
    elapsed = time.perf_counter() - begin
    outcomes = {}
    with torch.no_grad():
        for offset in [0, 1]:
            shifted = test.clone()
            shifted[:, 12:] = shifted[:, 12:].roll(offset, dims=1)
            correct = predict(shifted).argmax(1) == answers
            outcomes["shift" if offset else "clean"] = dict(accuracy=correct.float().mean().item(),
                old_domain_accuracy=correct[test_domains < 2].float().mean().item())
    return dict(seed=seed, arm=arm, updates=800, train_seconds=elapsed, outcomes=outcomes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", required=True, type=int)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    torch.set_num_threads(1)
    order = ["dense", "hard"] if args.seed % 2 else ["hard", "dense"]
    rows = [experiment(args.seed, arm) for arm in order]
    args.output.parent.mkdir(exist_ok=True, parents=True)
    args.output.write_text(json.dumps(rows, indent=2))
    print(json.dumps({"steps": 1600}))
