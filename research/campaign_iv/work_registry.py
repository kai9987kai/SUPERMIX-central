"""Persistent remaining-work registry (data/registry/REMAINING_WORK.json), regenerated from actual state, never from prose.

Sources: NEXUS experiment table (queued/running/completed/failed c4_* jobs), DEPTH_ASSESSMENT.json (missing criteria per
repository), the single-run list, the simulator list and a fixed list of named deep investigations. Each item records the
fields required by the Campaign V brief. A re-run preserves manually added fields (notes/blocker) keyed by item id.
States: unplanned | protocol_designed | awaiting_resources | queued | running | paused | interrupted | completed |
inconclusive | failed | blocked | inapplicable.
"""
import json, sqlite3, time
from pathlib import Path

ROOT = Path(r"C:\Users\kai99\Desktop\kjk")
OUT = ROOT / "data/registry/REMAINING_WORK.json"
DEEP = [
    ("supermix_factorial_A", "Supermix", "v89 arch x v89 corpus (exposure control)", "supermix_factorial_leg.py --arm A", "c4_fact_A_leg", 19.5),
    ("supermix_factorial_B", "Supermix", "v89 arch x v93 corpus (data-only)", "supermix_factorial_leg.py --arm B", "c4_fact_B_leg", 19.5),
    ("supermix_factorial_C", "Supermix", "v93 arch x v89 corpus (architecture-only)", "supermix_factorial_leg.py --arm C", "c4_fact_C_leg", 19.5),
    ("supermix_factorial_D", "Supermix", "v93 arch x v93 corpus (full, matched rerun)", "supermix_factorial_leg.py --arm D", "c4_fact_D_leg", 19.5),
    ("supermix_v93_component_ablations", "Supermix", "ablate born experts / appended layer / routing at inference", "unplanned", None, 2),
    ("supermix_unseen_generators", "Supermix", "Level A-E frozen evaluation sets (unseen generators, compositional OOD)", "unplanned", None, 6),
    ("tether_ii_common_mode", "Supermix-Tether", "fallback / diversity / abstention / recomputation under common-mode failure", "unplanned", None, 4),
    ("cl_constrained_replay", "SONAPSE", "replay-constrained continual learning frontier with matched storage", "unplanned", None, 3),
    ("oneiris_multistep_planning", "SONAPSE-ONEIRIS", "multi-step objectives, scheduled sampling, closed-loop planning utility", "unplanned", None, 6),
    ("recursion_dynamics_classes", "SONAPSE-RECURSION", "smooth/oscillatory/chaotic/spiking/closed-loop vs linear/RNN/state-space", "unplanned", None, 4),
    ("genesis_multigeneration", "GenesisEngine", "multi-generation evolution vs plasticity vs shuffled reward", "unplanned", None, 8),
    ("evo_omega_confirmatory", "Evo-OMEGA", ">=12 paired seeds, prespecified primary endpoint, Holm", "unplanned", None, 6),
    ("spectra_online", "SONAPSE-SPECTRA", "H2/H3/H7a with original external datasets (needs network + download approval)", "unplanned", None, 3),
    ("symbiosis_primary", "SONAPSE-SYMBIOSIS", "native 5-seed primary transfer protocol", "unplanned", None, 3),
    ("lattice_improved_baselines", "SONAPSE-LATTICE", "representation/control with stronger reactive and linear baselines", "unplanned", None, 2),
]


def main():
    prev = {}
    if OUT.exists():
        prev = {i["id"]: i for i in json.loads(OUT.read_text()).get("items", [])}
    db = sqlite3.connect(ROOT / "data/nexus.db")
    exps = {eid: (st, json.loads(p)) for eid, st, p in db.execute("select experiment_id,status,payload from experiments where experiment_id like 'c4_%' or experiment_id like 'c5_%'")}
    items = []

    def add(item):
        keep = prev.get(item["id"], {})
        for k in ("notes", "blocker_override"):
            if k in keep: item[k] = keep[k]
        items.append(item)

    for eid, (st, p) in sorted(exps.items()):
        repo = p["project_id"].split("/")[-1]
        add(dict(id=eid, repository=repo, objective=p.get("hypothesis"), protocol=p["training_config"].get("entrypoint"),
                 source_revision=p.get("git_revision"), baseline=p.get("baseline_identity"), resources="1 worker slot",
                 estimated_compute_h=round(p["training_config"].get("timeout_sec", 0) / 3600, 2), dependencies=[],
                 state={"queued": "queued", "running": "running", "completed": "completed", "failed": "failed"}.get(st, st),
                 completion_criteria="native receipt with returncode 0, outputs differ from prior seeds where seeds changed",
                 evidence=p.get("raw_artifact_refs") or [], blocker=None,
                 next_action="analyse outputs vs Campaign III" if st == "completed" else ("investigate failure" if st == "failed" else "wait for worker")))
    depth = json.loads((ROOT / "data/reports/campaign_iv/DEPTH_ASSESSMENT.json").read_text())
    try: dispo = json.loads((ROOT / "data/registry/depth_dispositions.json").read_text())
    except OSError: dispo = {}
    for r in depth:
        for m in r["missing"]:
            add(dict(id=f"depth_{r['repository']}_{m}", repository=r["repository"], objective=f"satisfy depth criterion: {m}",
                     protocol="to design (repository-specific)", source_revision=None, baseline=None, resources="tbd", estimated_compute_h=None,
                     dependencies=[], state=dispo.get(f"depth_{r['repository']}_{m}", {}).get("state") or ("queued" if r["queued_c4"] else "unplanned"),
                     completion_criteria=f"criterion '{m}' satisfied by a genuine run",
                     evidence=[], blocker=None, next_action="design protocol" if not r["queued_c4"] else "await queued replication"))
    for iid, repo, obj, proto, prefix, hours in DEEP:
        legs = {e: s for e, (s, _) in exps.items() if prefix and e.startswith(prefix)}
        state = ("running" if "running" in legs.values() else "queued" if "queued" in legs.values()
                 else "completed" if legs and all(s == "completed" for s in legs.values()) and prefix else ("unplanned" if proto == "unplanned" else "protocol_designed"))
        add(dict(id=iid, repository=repo, objective=obj, protocol=proto, source_revision=None, baseline=None, resources="1 worker slot, <= 8 h/day",
                 estimated_compute_h=hours, dependencies=[], state=state, completion_criteria="see objective; matched controls; held-out evaluation",
                 evidence=sorted(legs), blocker=None, next_action="queue legs" if state == "protocol_designed" else ("design protocol" if state == "unplanned" else "wait")))
    from collections import Counter
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(dict(generated=time.strftime("%Y-%m-%dT%H:%M:%S"), counts=Counter(i["state"] for i in items), items=items), indent=1))
    print(Counter(i["state"] for i in items), len(items))


if __name__ == "__main__":
    main()
