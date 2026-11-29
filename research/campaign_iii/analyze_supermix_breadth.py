"""Paired analysis for the Campaign III SUPERMIX breadth studies (lineage, Expanse-v2 R-CNS-006, ANTIPODE)."""
import glob, json, os, sys
from math import comb

ROOT, ARCHIVED_ANTIPODE = sys.argv[1], sys.argv[2]


def mc(a, b):
    n = a + b
    if n == 0:
        return 1.0
    k = min(a, b)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


R = {}
for f in glob.glob(os.path.join(ROOT, "lineage", "*.replies.jsonl")):
    lab = os.path.basename(f).split(".replies")[0]
    R[lab] = {(r["task"], r["prompt"]): bool(r["correct"]) for r in map(json.loads, open(f, encoding="utf-8"))}
out = {"panel_seed": 4242, "scores": {l: dict(correct=sum(v.values()), n=len(v), acc=sum(v.values()) / len(v)) for l, v in R.items()}, "contrasts": []}
for a, b in [("v86", "v87"), ("v87", "v88"), ("v88", "v89"), ("v89", "v91_control"), ("v91_control", "v91_cns_connectome"),
             ("v91_cns_rewired", "v91_cns_connectome"), ("v91_control", "v91_cns_rewired"), ("v89", "v93_neurogenesis"),
             ("v93_neurogenesis", "v100_scf_balanced"), ("v100_scf_balanced", "v103_scf_synthesis"), ("v80", "v103_scf_synthesis")]:
    k = sorted(set(R[a]) & set(R[b]))
    oa = sum(R[a][x] and not R[b][x] for x in k)
    ob = sum(R[b][x] and not R[a][x] for x in k)
    c = dict(contrast=f"{b} minus {a}", n=len(k), diff=(sum(R[b][x] for x in k) - sum(R[a][x] for x in k)) / len(k), b_wins=ob, a_wins=oa, mcnemar_p=mc(oa, ob))
    out["contrasts"].append(c)
    print(f"{c['contrast']:42s} {c['diff']:+.3f} ({ob}/{oa}) p={c['mcnemar_p']:.4f}")
ex = []
for f in sorted(glob.glob(os.path.join(ROOT, "expanse", "rcns006_s*.json"))):
    j = json.load(open(f))
    r = {x["arm"]: x for x in j["rows"]}
    t, cc = (r[k]["final_eval"]["val_nats_per_char_pooled"] for k in ("dynamic_real", "dynamic_shuffled"))
    ex.append(dict(seed=j["replication_seed"], real=t, shuffled=cc, delta=t - cc, rel=(t - cc) / cc, steps=[x["steps_done"] for x in j["rows"]]))
mean_rel = sum(x["rel"] for x in ex) / len(ex)
out["expanse_rcns006"] = dict(rows=ex, mean_rel=mean_rel, success_rule="all real<shuffled AND mean relative delta <= -0.0025",
                              verdict="SUPPORTED" if all(x["delta"] < 0 for x in ex) and mean_rel <= -0.0025 else "NOT SUPPORTED")
an = json.load(open(os.path.join(ROOT, "antipode_primary_repo", "results", "primary_summary.json")))
old = json.load(open(ARCHIVED_ANTIPODE))
on = {c["comparison"]: c for c in old["paired_statistics_accuracy"]}
out["antipode"] = [dict(comparison=c["comparison"], new=c["mean_diff_a_minus_b"], ci=[c["boot_ci95_low"], c["boot_ci95_high"]], holm=c["p_holm_adjusted"],
                        archived=on[c["comparison"]]["mean_diff_a_minus_b"], identical=c["mean_diff_a_minus_b"] == on[c["comparison"]]["mean_diff_a_minus_b"])
                   for c in an["paired_statistics_accuracy"]]
json.dump(out, open(os.path.join(ROOT, "supermix_effects.json"), "w"), indent=1)
print("expanse", out["expanse_rcns006"]["verdict"], round(mean_rel, 5), "| antipode identical", sum(x["identical"] for x in out["antipode"]), "/ 9")
