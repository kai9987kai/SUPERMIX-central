"""Queue Campaign IV independent-replication panels for the single-run repositories on the persistent NEXUS worker.

Each job reruns the repository's own Campaign III genuine protocol at the same pinned commit with a NEW seed panel that
is disjoint from every seed used before. Where seeds live in a config file or a hard-coded list, a seed-list-only variant
is generated under research/campaign_iv/seed_variants/ (diffable: only the seed values differ) and injected with
native_protocol --inject (hash recorded in the receipt). Where the repository takes seeds on its CLI, only the CLI changes.
Only registers manifests; the worker executes them under the existing limits (1 job, 8 h/day, 15 GiB floor).
Usage: python queue_campaign_iv.py SONAPSE_REV SUPERMIX_REV [--dry-run]
"""
import json, re, sys, time
from pathlib import Path

ROOT = Path(r"C:\Users\kai99\Desktop\kjk")
CACHE = ROOT / "data/cache/repos"
OUT = ROOT / "data/reports/campaign_iv/replication"
VAR = ROOT / "SONAPSE-central/research/campaign_iv/seed_variants"
C3 = json.loads((ROOT / "data/workspaces/c4_single_run_configs.json").read_text())


def c3_args(repo):
    return list(C3[repo][0][2])


def set_output(args, path):
    a = list(args); i = a.index("--output"); a[i + 1] = str(path); return a


def json_variant(repo, rel, edit, tag):
    src = CACHE / repo / rel
    d = json.loads(src.read_text(encoding="utf-8")); edit(d)
    dst = VAR / repo / (Path(rel).stem + f".{tag}.json"); dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps(d, indent=2)); return f"{dst}={rel}"


def text_variant(repo, rel, old, new, tag):
    src = CACHE / repo / rel; s = src.read_text(encoding="utf-8")
    if s.count(old) != 1: raise SystemExit(f"{repo}/{rel}: expected exactly one '{old}'")
    dst = VAR / repo / (Path(rel).name + f".{tag}"); dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(s.replace(old, new), encoding="utf-8"); return f"{dst}={rel}"


def with_inject(args, inject):
    a = list(args); i = a.index("--") if "--" in a else len(a)
    return a[:i] + ["--inject", inject] + a[i:]


def replace_after(args, flag, value):
    a = list(args); i = a.index(flag); a[i + 1] = value; return a


JOBS = []


def job(repo, prog, args, seed, hyp, timeout, script="research/campaign_iii/native_protocol.py"):
    eid = f"c4_rep_{repo}"
    if "--timeout" in args:
        args = replace_after(args, "--timeout", str(timeout - 120))
    JOBS.append(dict(eid=eid, repo=repo, prog=prog, script=script, args=set_output(args, OUT / f"{eid}.json"), seed=seed, hyp=hyp, timeout=timeout))


def build():
    T = "c4seeds"
    a = with_inject(c3_args("NEUROWEAVE-N1"), json_variant("NEUROWEAVE-N1", "configs/primary.json", lambda d: d.__setitem__("seeds", list(range(301, 309))), T))
    job("NEUROWEAVE-N1", "sonapse", a, 301, "Independent 8-seed replication (301-308) of the native N1 primary protocol.", 3000)
    a = with_inject(c3_args("NEURO-VIRTUAL"), json_variant("NEURO-VIRTUAL", "configs/primary.json", lambda d: d.__setitem__("seeds", [606, 707, 808, 909, 1010]), T))
    job("NEURO-VIRTUAL", "sonapse", a, 606, "Independent 5-seed replication of the NEURO-VIRTUAL primary stage.", 6000)
    a = with_inject(c3_args("CROSSWIRE"), json_variant("CROSSWIRE", "configs/budgeted-experiments.json", lambda d: d.__setitem__("seeds", [18, 19, 20, 21, 22]), T))
    job("CROSSWIRE", "shared", a, 18, "First multi-seed panel (5 new seeds) of the CROSSWIRE budgeted study (C-III ran seed 17 only).", 12000)
    a = with_inject(c3_args("Mnemorph"), json_variant("Mnemorph", "configs/benchmark-smoke.json", lambda d: d.__setitem__("masterSeeds", [505, 606, 707, 808]), T))
    job("Mnemorph", "sonapse", a, 505, "Independent master-seed panel (505-808) of the Mnemorph benchmark.", 3400)
    a = with_inject(c3_args("Evolution-Paradox"), json_variant("Evolution-Paradox", "configs/budgets.json",
                    lambda d: d["seeds"].__setitem__("primary", list(range(9201, 9213))), T))
    job("Evolution-Paradox", "sonapse", a, 9201, "Independent 12-seed replication (9201-9212) of the Evolution-Paradox primary stage.", 6400)
    def morph(d):
        d["seeds"] = [s + 1000 for s in d["seeds"]]; d["heldout_sentinel_seeds"] = [s + 1000 for s in d["heldout_sentinel_seeds"]]
    a = with_inject(c3_args("SONAPSE-MORPHOGENESIS"), json_variant("SONAPSE-MORPHOGENESIS", "configs/morphogenesis/default_research_suite.json", morph, T))
    job("SONAPSE-MORPHOGENESIS", "sonapse", a, 1007, "Independent replication of the morphogenesis research suite on seeds shifted by +1000.", 3000)
    a = with_inject(c3_args("SUPERMIX-ANTIPODE"), json_variant("SUPERMIX-ANTIPODE", "configs/experiment_budgets.json",
                    lambda d: d["tiers"]["primary"].__setitem__("seeds", [606, 707, 808, 909, 1010]), T))
    job("SUPERMIX-ANTIPODE", "supermix", a, 606, "Independent 5-seed replication of the ANTIPODE 9-arm primary.", 13000)
    a = with_inject(c3_args("CORTEX-ECCNR"), text_variant("CORTEX-ECCNR", "scripts/run_experiments.py",
                    "replicates = [101, 202, 303, 404, 505]", "replicates = [606, 707, 808, 909, 1010]", T))
    job("CORTEX-ECCNR", "shared", a, 606, "Independent 5-replicate panel of the CORTEX-ECCNR primary on real FlyWire wiring.", 4800)
    a = replace_after(c3_args("NEUROGRAFT"), "--seeds", ",".join(str(s) for s in range(13200, 13208)))
    job("NEUROGRAFT", "shared", a, 13200, "Independent 8-seed replication of prioritised replay (study-replay).", 6000)
    a = replace_after(c3_args("QuantumBot"), "--seeds", "12")
    job("QuantumBot", "shared", a, 0, "Extended panel: 12 seeds (0-11; 5-11 new) x 20 generations of the native benchmark.", 6000)
    a = c3_args("TESSERA"); a += ["--seed=7777", "--replicates=12"]
    job("TESSERA", "sonapse", a, 7777, "Independent 12-replicate panel starting at seed 7777 of the TESSERA study.", 4000)
    a = replace_after(c3_args("didactic-lamp"), "--seeds", ",".join(str(s) for s in range(11, 21)))
    job("didactic-lamp", "shared", a, 11, "Independent 10-seed replication (11-20) of the resource-recovery intervention.", 6000)
    a = c3_args("morpheus"); a += ["--seeds", "12"]
    job("morpheus", "shared", a, 0, "Extended h1 panel (12 seeds, 6-11 new) of the self-model experiment.", 6400)
    a = replace_after(c3_args("SONAPSE-ORIGIN"), "--sample-size", "30")
    job("SONAPSE-ORIGIN", "sonapse", a, 30, "Doubled sample size (30 per condition) of the ORIGIN experiment suite.", 4800)
    a = replace_after(c3_args("Two-Soma-Neuron-Lab"), "--seeds", ",".join(str(s) for s in range(2001, 2021)))
    job("Two-Soma-Neuron-Lab", "sonapse", a, 2001, "Independent 20-seed panel (2001-2020) via the lab's own evaluateSeed.", 2400,
        script="research/campaign_iii/html_lab_bridge.py")
    a = replace_after(c3_args("NEUROWEAVE-LAB"), "--seed", "5353")
    job("NEUROWEAVE-LAB", "sonapse", a, 5353, "Independent replicate/topology assay at base seed 5353.", 1600, script="research/campaign_iii/html_lab_bridge.py")


if __name__ == "__main__":
    build()
    if "--dry-run" in sys.argv:
        for j in JOBS: print(j["eid"], " ".join(j["args"])[-180:])
        sys.exit()
    from nexus_research.config import NexusConfig
    from nexus_research.schemas import EvidenceQuality, ExperimentManifest, ExperimentStatus, Programme, RuntimeTier
    from nexus_research.storage import NexusStore
    revs = {"sonapse": sys.argv[1], "supermix": sys.argv[2], "shared": sys.argv[1]}
    store = NexusStore(NexusConfig.load()); existing = {e.experiment_id for e in store.list_experiments()}
    queued = []
    for j in JOBS:
        if j["eid"] in existing: continue
        url = "https://github.com/kai9987kai/" + ("SUPERMIX-central" if j["prog"] == "supermix" else "SONAPSE-central")
        prog = {"sonapse": Programme.SONAPSE, "supermix": Programme.SUPERMIX, "shared": Programme.SHARED}[j["prog"]]
        store.upsert_experiment(ExperimentManifest(
            experiment_id=j["eid"], project_id=f"github:kai9987kai/{j['repo']}", programme=prog, repository_url=url,
            git_revision=revs[j["prog"]], adapter_version="0.1.0", protocol="c4_independent_replication", hypothesis=j["hyp"],
            architecture_identity=f"{j['repo']} (C-III pinned commit)", dataset_identity="native protocol; disjoint seed panel",
            baseline_identity="the repository's own control arms; C-III run as reference", random_seed=j["seed"],
            status=ExperimentStatus.QUEUED, runtime_tier=RuntimeTier.PILOT, evidence_quality=EvidenceQuality.CONTROLLED_EXPERIMENT,
            training_config={"seed": j["seed"], "adapter": "original_repo_python", "repository_url": url, "entrypoint": j["script"],
                             "skip_help_probe": True, "cli_args": j["args"], "timeout_sec": j["timeout"], "campaign": "IV"}))
        queued.append(j["eid"]); time.sleep(0.01)
    print(json.dumps({"queued": queued, "count": len(queued)}, indent=1))
