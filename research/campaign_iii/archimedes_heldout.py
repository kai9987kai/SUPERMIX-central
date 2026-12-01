"""Campaign III workaround for supermix-archimedes: graft ablation on provably held-out text.

The trainer's own dev split cannot be rebuilt: it needs fly_run/experience.jsonl, which exists nowhere.
Instead this uses rows that could not have been seen in training:
  * Supermix-Expanse-v2 `expanse/data/v3/fresh_{omni,code,math}.jsonl`, first committed 2026-09-24, three days after the
    Archimedes final checkpoint was published (HF Kai9987kai/archimedes-final-model, 2026-09-21);
  * any row whose exact (user, assistant) pair occurs in Archimedes' own training corpus/*.jsonl is removed.
Per held-out row, the model's own next-token loss on the assistant reply is computed under three of its native
forward switches: full (grafts on), use_fly=False (fly core off), skip_grafts=True (all grafts bypassed).
Paired by row; the primary contrast is skip_grafts minus full (positive = the grafts help on unseen text).
Encoding uses the trainer's own encode_rows and OmniCore.featurize.
"""
import argparse
import hashlib
import json
import random
import statistics as st
import sys
import time
from pathlib import Path

import torch


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--archimedes", type=Path, required=True, help="supermix-archimedes checkout")
    ap.add_argument("--checkpoint", type=Path, required=True)
    ap.add_argument("--fresh", type=Path, required=True, help="Supermix-Expanse-v2/expanse/data/v3")
    ap.add_argument("--per_family", type=int, default=200)
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--output", type=Path, required=True)
    a = ap.parse_args()
    for p in (a.archimedes / "archimedes", a.archimedes / "archimedes" / "src", a.archimedes / "archimedes" / "src" / "champion"):
        sys.path.insert(0, str(p))
    import train_archimedes as T
    from archimedes_core import OmniCore, load_archimedes

    torch.set_num_threads(4)
    model, tok, payload = load_archimedes(str(a.checkpoint))
    model.eval()
    seen = {(r["user"], r["assistant"]) for r in T.load_replay(a.archimedes)}
    rng = random.Random(a.seed)
    rows, dropped_overlap = [], 0
    for fam in ("omni", "code", "math"):
        fam_rows = [json.loads(l) for l in open(a.fresh / f"fresh_{fam}.jsonl", encoding="utf-8")]
        clean = [r for r in fam_rows if (r["user"], r["assistant"]) not in seen]
        dropped_overlap += len(fam_rows) - len(clean)
        for r in rng.sample(clean, min(a.per_family, len(clean))):
            rows.append({"user": r["user"], "assistant": r["assistant"], "family": fam})
    x, y, meta, dropped_long = T.encode_rows(rows, tok, 128)
    feats = OmniCore.featurize([r["user"] for r in meta])
    conds = {"full": {}, "fly_off": {"use_fly": False}, "skip_grafts": {"skip_grafts": True}}
    losses = {c: [] for c in conds}
    t0 = time.perf_counter()
    with torch.no_grad():
        for i in range(x.shape[0]):
            for c, kw in conds.items():
                out = model(x[i:i + 1], labels=y[i:i + 1], omni_features=feats[i:i + 1], **kw)
                losses[c].append(float(out.loss))

    def boot(d, n=5000):
        r = random.Random(7)
        m = sorted(st.fmean(r.choices(d, k=len(d))) for _ in range(n))
        return [m[int(.025 * (n - 1))], m[int(.975 * (n - 1))]]

    fams = [r["family"] for r in meta]
    summary = {}
    for scope in ("all", "omni", "code", "math"):
        idx = [i for i, f in enumerate(fams) if scope == "all" or f == scope]
        s = {c: st.fmean(losses[c][i] for i in idx) for c in conds}
        for alt in ("skip_grafts", "fly_off"):
            d = [losses[alt][i] - losses["full"][i] for i in idx]
            s[f"{alt}_minus_full"] = {"mean": st.fmean(d), "ci95": boot(d), "n": len(d)}
        summary[scope] = s
    ck = hashlib.sha256(a.checkpoint.read_bytes()).hexdigest()
    out = dict(checkpoint_sha256=ck, n_rows=len(meta), dropped_overlap_with_training_corpus=dropped_overlap, dropped_too_long=dropped_long,
               provenance="fresh rows first committed 2026-09-24; Archimedes final published 2026-09-21", summary=summary,
               seconds=time.perf_counter() - t0, gate_report=model.gate_report())
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(out, indent=1, default=float))
    print(json.dumps({"steps": 0, "native_counter": "heldout_evaluation", "environment_interactions": len(meta) * 3}))


if __name__ == "__main__":
    main()
