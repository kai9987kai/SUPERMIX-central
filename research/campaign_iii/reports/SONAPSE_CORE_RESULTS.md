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

## Not yet run (next window)

SONAPSE-CONNECTOME, SONAPSE-SCX, SONAPSE-ORIGIN, Graft-brain (custom drivers needed); CORTEX-ECCNR (needs the FlyWire acquisition step); and the HTML labs SONAPSE-FRACTAL, NEUROWEAVE-LAB, Two-Soma-Neuron-Lab, FLY-DIAMOND-NEXUS and ODDITY-LAB (Playwright bridges needed).
