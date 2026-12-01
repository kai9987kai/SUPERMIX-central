# Campaign V: scientific results and state (2026-12-01, end of day)

Status words are exact:
- **completed:** a finished run, analysed.
- **pilot:** a one-seed smoke test; direction only, no claim.
- **queued:** on the persistent worker, not yet run.
- **designed:** a protocol written down, not queued.

## Completed and analysed
| Study | Result |
|---|---|
| Independent replications (Campaign IV panels) | QuantumBot null vs linear replicated (7 new seeds). CORTEX-ECCNR null replicated (5 replicates). ANTIPODE replicated: no failure-guided arm beats positive fine-tuning; only extra positive data helps (0.332 vs 0.317). Two-Soma: a **stronger negative**, biological soma variants −2.1 to −3.2 pts held-out with CIs excluding 0. didactic-lamp: persistence +66 ticks (7/10). **morpheus is not independent** (identical to C-III; fixed tissue set). See `INDEPENDENT_REPLICATION_REPORT.md`. |
| Depth-gap dispositions | All 238 missing criteria classified: 197 designed, 32 inapplicable with justification (tools / meta repositories / deterministic single-checkpoint evaluations), 5 completed with linked evidence, 4 queued. Independent-replication gaps 37 → 29. `REPOSITORY_SCIENTIFIC_DEPTH.{csv,json}`. |
| SUPERMIX evaluation sets | Levels A–E (685 problems) **frozen and committed before any scoring** (SUPERMIX-central `1903e55`, per-file sha256 in `FREEZE.json`). |
| Evo-OMEGA preregistration | Frozen before data (SONAPSE-central `research/campaign_v/EVO_OMEGA_PREREGISTRATION.json`): one primary endpoint, 3 primary contrasts, 16 seed pairs, Holm. |

## Pilot (one seed; direction only)
| Study | Pilot observation |
|---|---|
| TETHER-II (seed 701) | Common-mode accuracy: Tether 1.0 % → **Tether + independent raw-pixel fallback 90.2 %**; clean 0.959 → 0.965. Disagreement detects common-mode corruption with AUROC 0.999. **Confidence-gated recomputation fails** (Tether is confident on fabricated evidence, so the gate never fires). Abstention gives 0 % coverage on corrupted rows. Caveat: the raw classifier alone matches Tether on clean data in this toy. |
| Constrained-replay CL (seed 1, split digits) | Generative per-class Gaussian replay (1,280 floats) 0.623 > raw replay at 10× the storage (0.527) > compressed (0.479) > raw at equal storage (0.435) > none (0.198). |
| RECURSION (2 seeds) | The host excels on smooth and oscillatory systems. It **saturates at its clip on discontinuous/spiking systems** (register, automaton, LIF: RMSE ≈ 7–8 vs ≈ 0.3 linear/AR(2)). Chaotic: nothing beats hold. The validation gate selects sensibly. |
| ONEIRIS utility (1 checkpoint, 1 arena) | Reactive policy 100 % success vs native imagined planning 53 % (oracle 91 %): imagination may be a net cost. |
| GenesisEngine (controlled mode, 1,800 ticks) | Generations now advance (Campaign III open mode reached ~2). Genetic arm's held-out frozen foraging 24.8 → 31.4 across 3 generations. |

## Queued on the persistent worker (accounted; 4 h/day factorial share)
- TETHER-II: 7 seeds.
- Constrained-replay CL: 10 seeds.
- RECURSION: 20-seed panel.
- SUPERMIX unseen-generator scoring: v89, v93, v93 CNS-off.
- Evo-OMEGA confirmatory: gen_001, gen_002, gen_003.
- ONEIRIS: utility (15 checkpoints) + horizon 1/4/8 (5 seeds).
- GenesisEngine: 6 seeds × 20 generations.
- SYMBIOSIS: native 5-seed primary.
- Replications: CausalTrace (seed 7777), FRACTAL (worlds 10–19), Archimedes (seed 3030).
- Reproducibility reruns: HYPERION-20, 5 re-queued heavy simulators.
- EnviroGen sections B–E; NEUROGRAFT (3rd attempt).
- SUPERMIX factorial arms A–D (milestone round-robin).

## Designed, not yet queued
- 197 depth-gap investigations (one per repository).
- A morpheus protocol that varies tissue generation.
- sonapse-evo repair (Campaign II failure).
- Supermix-expanse v1 independent evaluation.
- SPECTRA H2/H3/H7a online. **Needs your approval to download the external datasets.**
- LATTICE with stronger baselines.
- NEUROGRAFT transfer to the ONEIRIS substrate.
- Bit-exact verification that a resumed factorial leg matches an uninterrupted control (random-number and data-position state). **Not yet verified.**
