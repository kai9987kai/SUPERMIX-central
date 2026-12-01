"""Campaign V: TETHER-II -- can an independent evidence channel rescue common-mode specialist failure?

Native Tether v2 receivers (pinned 5edc921, unmodified `_train_receiver`) on a new partition (data_seed 4271).
Common-mode failure = native `damage_common`: all three experts emit the same fabricated class for the queried source,
so the specialist evidence alone cannot contain the answer. The added channel is INDEPENDENT of the specialists: a
multinomial logistic-regression digit classifier on the raw 8x8 pixels of the queried source image, fitted on TRAIN
images only. Batches already carry `image_ids`; answers use the native `task_targets(digit, operation)`.
Systems
  iit, tether                    single native receivers
  ens_iit3                       3 IIT receivers, mean softmax (conventional ensemble; 3x receiver cost)
  tether_fallback                replace Tether's answer by the raw-channel answer when the raw classifier's confidence in
                                 its digit exceeds tau_f AND its implied answer differs from Tether's
  tether_recompute               consult the raw channel only when Tether's max-probability < tau_c (conditional cost)
  tether_abstain                 abstain when Tether and the raw channel disagree (selective prediction)
  raw_only                       raw-channel answer alone (reference: is Tether still needed?)
tau_f, tau_c are chosen on VALIDATION images using clean + damage_one + damage_two only; damage_common is never used
for selection. Metrics per condition: accuracy, ECE, coverage/selective risk (abstain), recovery rate on rows whose
specialist evidence was corrupted, failure-detection AUROC of the disagreement score, fraction of rows using the raw
channel (cost).
"""
import argparse, json, subprocess, sys
from pathlib import Path
import numpy as np

PIN = "5edc921e94265dbb68d1a37bd989e3f45f01dbbd"
CONDS = ("heldout_independent", "seen_independent", "heldout_reversed", "damage_one", "damage_two", "damage_common")
SELECT = ("heldout_independent", "seen_independent", "damage_one", "damage_two")


def ece(conf, corr, bins=15):
    e = 0.0
    for lo, hi in zip(np.linspace(0, 1, bins + 1)[:-1], np.linspace(0, 1, bins + 1)[1:]):
        m = (conf > lo) & (conf <= hi)
        if m.any(): e += m.mean() * abs(conf[m].mean() - corr[m].mean())
    return float(e)


def auroc(score, pos):
    pos = pos.astype(bool)
    if pos.all() or (~pos).all(): return None
    o = np.argsort(score); r = np.empty(len(score)); r[o] = np.arange(1, len(score) + 1)
    return float((r[pos].sum() - pos.sum() * (pos.sum() + 1) / 2) / (pos.sum() * (~pos).sum()))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--tether", type=Path, required=True)
    ap.add_argument("--seed", type=int, required=True); ap.add_argument("--output", type=Path, required=True)
    a = ap.parse_args()
    if subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=a.tether, text=True).strip() != PIN:
        raise SystemExit("Tether revision mismatch")
    sys.path.insert(0, str(a.tether))
    import torch
    import tether.experiment as E
    from tether.data import load_digits_split, fit_donors, task_targets
    from sklearn.datasets import load_digits
    from sklearn.linear_model import LogisticRegression
    torch.set_num_threads(2)
    cfg = E.StudyConfig(seeds=(a.seed,), arms=("iit", "tether"), data_seed=4271, phase="confirmation", protocol="v2")
    split = load_digits_split(seed=cfg.data_seed)
    X, y = load_digits(return_X_y=True)
    labels = split["labels"].numpy() if hasattr(split["labels"], "numpy") else np.asarray(split["labels"])
    assert (labels == y).all(), "split ids must index sklearn digits in order"
    tr = np.asarray(split["train"]); raw = LogisticRegression(max_iter=3000).fit(X[tr] / 16.0, y[tr])
    _, post, _ = fit_donors(split, seed=E._event_seed(a.seed, "donors"), steps=cfg.donor_steps); post = post.detach()
    rec = {}
    models = {"tether": E._train_receiver(post, split, cfg, a.seed * 10 + 3, "tether")[0]}
    for k in range(3):
        models[f"iit{k}"] = E._train_receiver(post, split, cfg, a.seed * 10 + k, "iit")[0]

    def evaluate(validation):
        c2 = E.StudyConfig(**{**cfg.__dict__, "phase": "development" if validation else "confirmation"})
        out = {}
        for c in CONDS:
            b = E._batch(post, split, c2, a.seed, c, validation=validation)
            with torch.no_grad():
                P = {m: torch.softmax(mod(b["donors"], b["query"], b["context"]), -1).numpy() for m, mod in models.items()}
            src = b["query"][:, 0].numpy(); op = b["query"][:, 1]
            img = b["image_ids"].numpy()[np.arange(len(src)), src]
            rp = raw.predict_proba(X[img] / 16.0); rd = rp.argmax(1)
            raw_ans = task_targets(torch.tensor(rd), op).numpy()
            corrupted = np.zeros(len(src), bool)
            if c.startswith("damage"):
                ex = b["damaged_experts"].numpy(); corrupted[:] = True  # the queried source's experts were replaced
            out[c] = dict(P=P, y=b["target"].numpy(), raw_ans=raw_ans, raw_conf=rp.max(1), corrupted=corrupted)
        return out

    val, test = evaluate(True), evaluate(False)

    def system(d, name, tf=None, tc=None):
        t = d["P"]["tether"]; ta, tconf = t.argmax(1), t.max(1)
        use = np.zeros(len(ta), bool); abst = np.zeros(len(ta), bool)
        if name == "iit": p = d["P"]["iit0"]; return p.argmax(1), p.max(1), use, abst
        if name == "ens_iit3": p = np.mean([d["P"][f"iit{k}"] for k in range(3)], 0); return p.argmax(1), p.max(1), use, abst
        if name == "tether": return ta, tconf, use, abst
        if name == "raw_only": return d["raw_ans"], d["raw_conf"], np.ones(len(ta), bool), abst
        disagree = d["raw_ans"] != ta
        if name == "tether_fallback":
            use = disagree & (d["raw_conf"] > tf)
        elif name == "tether_recompute":
            use = (tconf < tc) & disagree
        elif name == "tether_abstain":
            abst = disagree; return ta, tconf, np.ones(len(ta), bool), abst
        pred = np.where(use, d["raw_ans"], ta); conf = np.where(use, d["raw_conf"], tconf)
        return pred, conf, use, abst

    def score(data, name, tf=None, tc=None):
        r = {}
        for c in CONDS:
            d = data[c]; pred, conf, use, abst = system(d, name, tf, tc); corr = (pred == d["y"]).astype(float)
            keep = ~abst
            r[c] = dict(acc=float(corr.mean()), ece=ece(conf, corr), raw_channel_use=float(use.mean()),
                        coverage=float(keep.mean()), selective_acc=float(corr[keep].mean()) if keep.any() else None)
        return r

    grid = [0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.99]
    sel = lambda name, key: max(grid, key=lambda t: np.mean([score(val, name, **{key: t})[c]["acc"] for c in SELECT]))
    tf, tc = sel("tether_fallback", "tf"), sel("tether_recompute", "tc")
    res = {n: score(test, n, tf=tf, tc=tc) for n in ("iit", "ens_iit3", "tether", "raw_only", "tether_fallback", "tether_recompute", "tether_abstain")}
    # failure detection: can Tether-vs-raw disagreement flag corrupted rows? (clean vs damage_common pooled)
    dc, cl = test["damage_common"], test["heldout_independent"]
    sc = np.concatenate([(dc["raw_ans"] != dc["P"]["tether"].argmax(1)) * dc["raw_conf"], (cl["raw_ans"] != cl["P"]["tether"].argmax(1)) * cl["raw_conf"]])
    lab = np.concatenate([np.ones(len(dc["y"])), np.zeros(len(cl["y"]))])
    out = dict(seed=a.seed, data_seed=cfg.data_seed, tether_pin=PIN, tau_fallback=tf, tau_recompute=tc,
               raw_classifier_test_digit_acc=float(raw.score(X[np.asarray(split["test"])] / 16.0, y[np.asarray(split["test"])])),
               systems=res, common_mode_detection_auroc=auroc(sc, lab),
               cost_note="raw channel = 64x10 logistic regression per consulted row; ens_iit3 = 3 receivers")
    a.output.parent.mkdir(parents=True, exist_ok=True); a.output.write_text(json.dumps(out, indent=1))
    print(json.dumps({"steps": 4 * cfg.steps, "native_counter": "tether_receiver_optimizer_steps"}))


if __name__ == "__main__":
    main()
