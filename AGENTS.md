# SUPERMIX-CENTRAL — Agent Retrieval & Research Guide

This repository is part of the **SONAPSE-CENTRAL & SUPERMIX-CENTRAL** unified NEXUS scientific evidence ecosystem.

## 5-Level Layered Evidence Retrieval
1. **Level 1 — Executive Context:** Read `research/context_all_omnis-prime.md` and `research/SCIENTIFIC_REPORT_all.md`.
2. **Level 2 — Discipline Context:** Read `research/context_supermix_general.md` and `research/supermix_lineage.json`.
3. **Level 3 — Mechanism & Architecture Catalogue:** Query `research/mechanisms.json` and `research/architectures.json`.
4. **Level 4 — Scientific Evidence & Negative Results:** Query `Kai9987kai/SUPERMIX-EVIDENCE` (Hugging Face dataset) or local `data/archive/historical_experiments/`, `data/archive/new_experiments/`, and `data/archive/negative_results/`.
5. **Level 5 — Original Sources & Checkpoints:** Retrieve original papers from `Kai9987kai/NEXUS-RESEARCH-PAPERS` / `Kai9987kai/SUPERMIX-RESEARCH` and `.pt`/`.npz` checkpoints from `Kai9987kai/SUPERMIX-CHECKPOINTS`.

## Installing Shared Runtime
`SUPERMIX-central` depends on `nexus-research>=0.1.0` (canonical source hosted in `SONAPSE-central/packages/nexus_research`, with zero circular dependency).

## Key Rules
- Never pool configuration/seed/DOM-diagnostic keys with scientific outcome metrics.
- Always distinguish `original_repo_script` / `original_html_lab` runs from `nexus_reference_baseline` runs.
- Preserve all failed runs and negative findings (`SUPERMIX-ANTIPODE`).
