"""SUPERMIX-CENTRAL mechanism registry and programme integration."""

from __future__ import annotations

from typing import List

from nexus_research.config import NexusConfig
from nexus_research.schemas import MechanismRecord, Programme
from nexus_research.storage import NexusStore

SUPERMIX_MECHANISMS: List[MechanismRecord] = [
    MechanismRecord(
        mechanism_id="mech_moe_routing",
        name="Mixture-of-Experts (MoE) Routing",
        programme=Programme.SUPERMIX,
        description="Softmax-gated specialist sub-networks with router entropy monitoring to detect routing collapse.",
        originating_projects=["Supermix", "Supermix-Expanse-v2", "Supermix-Aether"],
        compatibility_constraints=["Requires balanced router gradients; susceptible to expert collapse without entropy monitoring."],
        computational_cost_notes="Linear in active experts per forward pass.",
        scientific_confidence="preliminary",
        candidate_improvements=["Test homeostatic router regularisation from SONAPSE."],
    ),
    MechanismRecord(
        mechanism_id="mech_model_distillation",
        name="Knowledge Distillation & Grafting",
        programme=Programme.SUPERMIX,
        description="Transferring representations or attaching specialist modules onto existing checkpoints without overwriting validated weights.",
        originating_projects=["Supermix-Tether", "NEUROGRAFT", "Graft-brain"],
        compatibility_constraints=["Requires compatible hidden representations and safe weights_only checkpoint loading."],
        scientific_confidence="preliminary",
    ),
    MechanismRecord(
        mechanism_id="mech_failure_guided",
        name="Failure-Guided / Antipode Learning",
        programme=Programme.SUPERMIX,
        description="Systematic preservation and diagnostic analysis of failed training runs, correlated specialist errors, and regressions.",
        originating_projects=["SUPERMIX-ANTIPODE", "FAULTLINE", "CROSSWIRE"],
        compatibility_constraints=["Must separate exploratory failure diagnostics from confirmatory evaluation."],
        scientific_confidence="preliminary",
    ),
]


def register_supermix_programme(config: NexusConfig | None = None) -> int:
    cfg = config or NexusConfig.load()
    store = NexusStore(cfg)
    for mech in SUPERMIX_MECHANISMS:
        store.upsert_mechanism(mech)
    return len(SUPERMIX_MECHANISMS)
