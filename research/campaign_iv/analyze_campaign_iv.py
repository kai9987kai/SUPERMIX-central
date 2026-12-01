"""Campaign IV analysis: builds data/reports/campaign_iv/*.json summaries from the raw per-seed outputs."""
import collections, glob, json, math, random, statistics as st
from pathlib import Path

ROOT = Path(r"C:\Users\kai99\Desktop\kjk")
W, OUT = ROOT / "data/workspaces", ROOT / "data/reports/campaign_iv"


def boot(d, n=5000):
    r = random.Random(7); m = sorted(st.fmean(r.choices(d, k=len(d))) for _ in range(n))
    return [m[int(.025 * (n - 1))], m[int(.975 * (n - 1))]]


def sign_p(d):
    k, n = sum(x > 0 for x in d), sum(x != 0 for x in d)
    if not n: return 1.0
    t = sum(math.comb(n, i) for i in range(0, min(k, n - k) + 1)) / 2 ** n
    return min(1.0, 2 * t)


def paired(d):
    return dict(mean=st.fmean(d), ci95=boot(d), n=len(d), positive=sum(x > 0 for x in d), sign_test_p=sign_p(d))


def oneiris():
    R = [json.load(open(f)) for f in sorted(glob.glob(str(W / "c4_oneiris/out/*.json")))]
    g = lambda r, a, s: next(x for x in r["rows"] if x["arm"] == a and x["requested_step"] == s)["heldout"]
    out = {"seeds": [r["seed"] for r in R], "means": {}, "contrasts": {}}
    metrics = ["first_error", "frame_mse", "position_mse", "last_error", "terminal_drift"]
    for k in metrics:
        out["means"][k] = {f"{a}@{s}": st.fmean(g(r, a, s)[k] for r in R) for a, s in
                           [("continued", 600), ("continued", 1200), ("continued", 2400), ("fresh", 600), ("fresh", 1200)]}
        for (a1, s1), (a2, s2) in [(("continued", 1200), ("continued", 600)), (("continued", 2400), ("continued", 1200)),
                                   (("continued", 1200), ("fresh", 600)), (("continued", 2400), ("fresh", 1200))]:
            out["contrasts"][f"{k}: {a1}{s1} - {a2}{s2}"] = paired([g(r, a1, s1)[k] - g(r, a2, s2)[k] for r in R])
    return out


def pareto():
    rows = [r for f in glob.glob(str(W / "c4_pareto/*.json")) for r in json.load(open(f))]
    agg = collections.defaultdict(list)
    for r in rows: agg[(r["lam"], r["lock"], r["replay"])].append(r)
    pts = [dict(lam=k[0], lock=k[1], replay=k[2], retention_old_mse=st.fmean(x["retention_old_mse"] for x in v),
                plasticity_mse=st.fmean(x["plasticity_mse"] for x in v), last_mse=st.fmean(x["last_mse"] for x in v), n=len(v)) for k, v in agg.items()]
    for p in pts:
        p["pareto_optimal"] = not any(q["retention_old_mse"] <= p["retention_old_mse"] and q["plasticity_mse"] <= p["plasticity_mse"] and
                                      (q["retention_old_mse"] < p["retention_old_mse"] or q["plasticity_mse"] < p["plasticity_mse"]) for q in pts)
    return dict(points=sorted(pts, key=lambda p: p["retention_old_mse"]), seeds=sorted({r["seed"] for r in rows}))


def digits():
    rows = [r for f in glob.glob(str(W / "c4_digits/*.json")) for r in json.load(open(f))]
    out = {}
    for proto in ("split", "permuted"):
        agg = collections.defaultdict(list)
        for r in rows:
            if r["protocol"] == proto: agg[(r["lam"], r["lock"], r["replay"])].append(r)
        base = {r["seed"]: r["mean_final_acc"] for r in agg[(0.0, 0.0, 0.0)]}
        out[proto] = [dict(lam=k[0], lock=k[1], replay=k[2], mean_final_acc=st.fmean(x["mean_final_acc"] for x in v),
                           old_acc=st.fmean(x["old_acc"] for x in v), plasticity_acc=st.fmean(x["plasticity_acc"] for x in v),
                           vs_none=paired([x["mean_final_acc"] - base[x["seed"]] for x in v]) if k != (0.0, 0.0, 0.0) else None)
                      for k, v in agg.items()]
    return out


def tether_faultline():
    R = [json.load(open(f)) for f in sorted(glob.glob(str(W / "c4_tf/out/*.json")))]
    if not R: return None
    systems = list(R[0]["systems"])
    conds = [c for c in R[0]["systems"]["single_iit"] if isinstance(R[0]["systems"]["single_iit"][c], dict)]
    for r in R:
        for s_ in systems:
            r["systems"][s_]["worst_recoverable_acc"] = min(r["systems"][s_][c]["acc"] for c in conds if c != "damage_common")
    out = {"note": "damage_common (all 3 experts emit the same fabricated class) is unrecoverable by construction; worst_recoverable_acc excludes it",
           "seeds": [r["seed"] for r in R], "panels": {r["seed"]: r["panels"] for r in R}, "systems": {}, "contrasts": {}}
    for s in systems:
        out["systems"][s] = dict(worst_recoverable_acc=st.fmean(r["systems"][s]["worst_recoverable_acc"] for r in R), worst_acc=st.fmean(r["systems"][s]["worst_acc"] for r in R),
                                 mean_acc=st.fmean(st.fmean(r["systems"][s][c]["acc"] for c in conds) for r in R),
                                 mean_ece=st.fmean(st.fmean(r["systems"][s][c]["ece"] for c in conds) for r in R),
                                 per_condition={c: st.fmean(r["systems"][s][c]["acc"] for r in R) for c in conds},
                                 recovery_damage_two=st.fmean(r["systems"][s]["recovery_damage_two"] for r in R),
                                 recovery_damage_common=st.fmean(r["systems"][s]["recovery_damage_common"] for r in R),
                                 receivers_trained=R[0]["systems"][s]["receivers_trained"])
    for a, b in [("single_tether", "single_iit"), ("ens_tether3", "ens_iit3"), ("fl_joint3", "ens_iit3"), ("fl_joint3", "ens_tether3"),
                 ("fl_joint3", "fl_accuracy3"), ("ens_iit3", "single_iit")]:
        for m in ("worst_recoverable_acc",):
            out["contrasts"][f"{m}: {a} - {b}"] = paired([r["systems"][a][m] - r["systems"][b][m] for r in R])
        out["contrasts"][f"mean_acc: {a} - {b}"] = paired([st.fmean(r["systems"][a][c]["acc"] - r["systems"][b][c]["acc"] for c in conds) for r in R])
    return out


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    res = dict(oneiris=oneiris(), memory_pareto=pareto(), memory_real_digits=digits(), tether_faultline=tether_faultline())
    (OUT / "CAMPAIGN_IV_RESULTS.json").write_text(json.dumps(res, indent=1, default=str))
    tf = res["tether_faultline"]
    if tf:
        for s, v in tf["systems"].items(): print(s, {k: round(x, 3) for k, x in v.items() if isinstance(x, float)})
        for k, v in tf["contrasts"].items(): print(k, round(v["mean"], 4), [round(x, 4) for x in v["ci95"]], f'{v["positive"]}/{v["n"]}', round(v["sign_test_p"], 3))
