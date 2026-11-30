# SONAPSE core studies — Campaign III (2026-11-29)

Each repository was copied fresh from a pinned commit. Archived `results/` were excluded, so every number below was regenerated from source by the repository's own runner. Raw receipts (every result file SHA-256 hashed) are in `campaign_iii/sonapse/`.

## Reproductions of preregistered native protocols

| Repository @ commit | Protocol | Outcome vs archived results | Label |
|---|---|---|---|
| NEUROWEAVE-N1 @ `1588d0c` | 8-seed primary (201–208, 500-step episodes) | **13,393 / 13,393** numeric fields identical (timings excluded) | Exact reproduction |
| NEURO-VIRTUAL @ `02d3219` | frozen 5-seed primary (`1.0.0-frozen-pre-primary`, sealed seed offset 9000) | **8,903** scientific fields identical. The only 3 differences are runtime/RAM measurements. 264 s vs 887 s archived. | Exact reproduction |
| SONAPSE-MORPHOGENESIS @ `3c1975b` | full 11-module deterministic suite | Two HEAD runs identical (781/781). Rerun at the archived results' own commit `be52c00` reproduces the archive exactly (780/780). HEAD differs from the archive in 97 fields (foundry 53, symbiosis 24, curiosity 7, architect 5, sentinel 4, genesis 3, chimera 1) because the code changed between 24 and 26 Nov. | Deterministic; **archived results are stale relative to current code** |

**Meaning.** These archived results are genuine and recomputable. MORPHOGENESIS's archive describes `be52c00`, not the current code. Its committed results should be regenerated, or labelled with their source commit.

## Independent-seed replications

### NEUROGRAFT @ pinned commit — replay schedules (`study-replay`)

The panel uses new seeds 13100–13107 (archived: 13000–13007) and the same budgets (0 / 4 / 16 / 64 replay updates). Endpoint: value-error MAE and action agreement on fresh goals after partial exposure.

| Budget | Prioritized MAE (new / archived) | Uniform MAE (new / archived) | Prioritized agreement (new / archived) | Uniform agreement (new / archived) |
|---|---|---|---|---|
| 4 | 0.167 / 0.295 | 0.289 / 0.431 | 0.774 / 0.573 | 0.452 / 0.208 |
| 16 | **0.059** / 0.145 | 0.245 / 0.395 | **0.948** / 0.885 | 0.490 / 0.303 |
| 64 | **0.004** / 0.038 | 0.092 / 0.228 | 1.000 / 1.000 | 0.869 / 0.648 |

**Replicated (8 new seeds):** prioritized replay reaches a given value accuracy with roughly 4× fewer replay updates than uniform replay. The new panel's no-replay baseline is easier (0.289 vs 0.431 MAE), so absolute values are not comparable across panels; the ordering and the gap are. Limit: aggregates only, since the native report gives no per-seed paired interval.

### SYNAPSE-X @ pinned commit — registered paired-seed experiments (exploratory)

New seeds 61–113 (8). **Exploratory:** the endpoint is the best fitness in the same environment used for evolution, so these are not held-out results.

| Experiment | Mean Δ (treatment − baseline) | 95 % CI | p | Notes |
|---|---|---|---|---|
| SX-004 imagination-assisted vs plain GA | −0.371 | [−0.812, −0.037] | 0.22 | Imagination made no difference on 4 / 8 seeds and hurt on 3 |
| SX-001 morphology co-evolution vs controller-only | +0.081 | [−0.469, +0.650] | 0.79 | No effect |

## Batch 2 (later on 2026-11-29)

| Repository | Protocol | Outcome | Label |
|---|---|---|---|
| SONAPSE-CONNECTOME | suite EXP_001–018 at archived seed 42 | 1,621 fields identical. The only 32 differences are eigenvector centralities differing by ≤ 7×10⁻¹⁶ (float rounding). | Exact reproduction |
| SONAPSE-CONNECTOME | same suite on 5 new seeds (101–505) | Of 10 recorded paired comparisons: **4 robust** (significant on 6/6 seeds, same sign): glutamate vs GABA activity (EXP_006), cortex vs subcortical (EXP_007), multimodal vs visual association (EXP_008), early vs late modularity (EXP_010). EXP_012 intact vs fast ablation keeps its sign but is significant on only 4/6. 3 comparisons flip sign across seeds. | Replicated (4); weakened (1); seed-dependent (3) |
| SONAPSE-SCX | research experiments A–J, full | 8/10 identical. G and H differ only in storage benchmarks (file bytes, compression ratio, save/load seconds), which depend on library version and machine. | Exact reproduction of scientific content |
| CORTEX-ECCNR | matched-budget primary on the **real FlyWire FAFB v783** subgraph (downloaded from Zenodo 10676866, hash-verified; topology hash `ea70dd96…` matches the archive, 256 nodes / 2,982 edges) | 79/83 outcome fields identical. 4 fields in one condition differ by < 0.4 % (floating-point run-to-run variation). **Task success 0 in every condition.** The fixed connectome has the best reward (−1.86); single-plastic, sequential-correction and parallel variants are no better. | Reproduced; plasticity **not supported** |
| SONAPSE-ORIGIN | experimental suite A–V (n = 15 per condition) | 22 preregistered tests by the suite's own statistics: 13 supported, 9 falsified (e.g. R, dynamic precision weighting: d = −3.9, falsified; T, small-Φ irreducibility: p = 0.09, falsified). Several "supported" effects are implausibly large (S, synergy: d = 177), which indicates treatment and control are separable by construction rather than a learned effect. | Executed; **synthetic-by-construction caveat**. Not used for ranking. |

Two driver errors in this batch were fixed and the jobs rerun:
- ORIGIN: `--results .` emptied the fresh copy. The driver now refuses the repository root.
- SCX: run as `sonapse_scx.cli`, because the package has no `__main__`.

## Still not run

- Graft-brain: see the 2026-11-30 section below. Correction to the earlier entry: it does have a headless `train` mode.

## Browser laboratories (headless research bridge)

`research/campaign_iii/html_lab_bridge.py` loads each pinned page in headless Chromium and calls only the lab's own experiment code (no page edits). FLY-DIAMOND runs its own Node benchmark directly. No page reported a console error.

| Lab | Experiment (lab's own code) | Result | Label |
|---|---|---|---|
| FLY-DIAMOND-NEXUS | `connectome-benchmark.cjs`, 6 arms vs `Syncytium_16B_Legacy`, paired bootstrap. Archived 20-seed panel plus 20 new seeds, 200 steps. | The archived panel reproduces exactly for RandomWalk, SingleBrain and Legacy. CentralComplex and Syncytium_16B differ slightly (code changed after the receipt); Syncytium_22B is new. **The "upgraded" Syncytium_16B is worse than the Legacy brain it replaced** on both panels: net score Δ CI [−146, −35] archived seeds, [−141, −50] new seeds. Syncytium_22B does not beat Legacy (CI spans 0 on both). | **Replicated regression** |
| ODDITY-LAB | `oddityTest.runBatch`: fixed vs grafted agents, 8 pairs per batch, its own t-interval. Page-default seed 4242 plus new 9001, 31337. | Grafted agents are worse on every batch: −25.8 pp [−31.1, −20.5], −27.0 pp [−30.7, −23.2], −29.1 pp [−31.3, −26.9] (24 pairs). | **Replicated negative** (grafting hurts) |
| Two-Soma-Neuron-Lab | `evaluateSeed`, default recall task. Point vs dual-soma vs open vs DSAG neurons. Seeds 1–3 (page default) plus 20 new seeds. | No architecture differs from point neurons: dual −1.5 pp [−3.4, +0.3], open −0.6 [−2.8, +1.8], DSAG +0.2 [−2.3, +2.4] held-out; stress accuracy likewise null. | **Null** (dual soma not supported) |
| NEUROWEAVE-LAB | its own 8-seed paired replication and 7-topology × 4-seed assay (default config, seed 4242; the bridge's seed override did not apply) | All arms and all topologies at **chance (≈ 50 %)** on the default task. Deltas are ±0.6 pp. | Default config does not learn; no mechanism evidence |

SONAPSE-FRACTAL: see the 2026-11-30 section below.

## Graft-brain and SONAPSE-FRACTAL (2026-11-30)

| Study | Design | Result | Label |
|---|---|---|---|
| Graft-brain: resumed vs fresh | Native headless `Simulation`. The repository's committed trained checkpoint (saved at step 15,926; the original is never written) is continued for 6,000 steps, vs a fresh brain with the same 8 grafted proxy connectomes. World seeds 1–3, auto curriculum, 12 episodes per run. | The **resumed state earns higher episode return on all 3 seeds**: +1.40, +1.12, +1.37 (mean +1.30). Success is rare in every arm (≈ 1/12 episodes; the rest time out). | **Validated (3/3 seeds)**: historical training transfers. These are training-curriculum episodes, not a held-out set. |
| Graft-brain: 8-connectome graft vs single | Fresh 8-proxy graft vs fresh single `proxy:flywire`, same seeds and steps | Return difference +1.37, +0.37, −1.07 (mean +0.22); success identical | **Not supported**: grafting 8 connectomes adds nothing measurable. |
| SONAPSE-FRACTAL | Click-driven bridge, lab's own controls. Default hybrid brain vs plasticity off vs random-sparse topology. 10 deterministic worlds (seed 9987 + 7919k), 6,000 agent ticks. | Every arm gathers ≈ 0 items and finds 0/6 beacons (one no-plasticity run found 1). Reward −4.45 / −4.46 / −4.25. The agent moves (≈ 1,050–1,270 units). Plasticity off is no worse. | **The default agent does not forage**, so there is no mechanism evidence. The lab's plasticity counter also keeps incrementing when the plasticity rate is set to 0. |

## Not yet run (next window)

All SONAPSE core repositories now have at least one native experiment.
