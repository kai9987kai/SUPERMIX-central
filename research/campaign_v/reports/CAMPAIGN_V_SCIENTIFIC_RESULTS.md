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

---

# Update 2026-12-02 (completed panels)

## TETHER-II: common-mode failure (8 seeds, partition 4271): **completed**
| Contrast | Δ accuracy | 95 % CI | Seeds | p (sign) |
|---|---|---|---|---|
| Tether + independent raw-pixel fallback − Tether, common-mode | **+0.903** (0.007 → 0.910) | [0.895, 0.911] | 8/8 | 0.008 |
| same, clean held-out | +0.001 | [0.000, 0.003] | — | — |
| Fallback − 3-IIT ensemble, two-expert damage | +0.083 | [0.040, 0.125] | 8/8 | 0.008 |
| Tether − raw-pixel classifier alone, clean | +0.006 | [0.003, 0.009] | 7/8 | 0.07 |
| Confidence-gated recomputation − Tether, common-mode | 0.000 | [0, 0] | 0/8 | 1 |

- Common-mode detection by Tether-vs-raw disagreement: AUROC 0.999.
- The fallback consults the raw channel on 0.1 % of clean rows and 92 % of common-mode rows.
- Calibration is unchanged (ECE 0.041).
- Abstention: 97.6 % coverage on clean rows (selective accuracy 0.974); abstains on 100 % of common-mode rows.
- **Conclusion:** common-mode failure is solvable only with an *independent* evidence channel. Confidence-based triggers cannot see confidently fabricated evidence.

## Constrained-replay continual learning (9 seeds; seed 8 timed out, re-queue): **completed**
| | Split (640 floats total) | Permuted (3,200 floats total) |
|---|---|---|
| none | 0.186 | 0.561 |
| raw replay | 0.456 | **0.671** |
| hard importance mask + raw replay | **0.553** | 0.621 |
| soft anchor + raw replay | 0.512 | 0.583 |
| compressed (2×2-pooled) | 0.409 | 0.634 |
| loss-prioritised replay | 0.310 | 0.546 |

- **Generative per-class Gaussian replay** (128 floats per class) matches or beats raw replay holding 10× the storage: split 0.559 vs 0.541, permuted 0.733 vs 0.751.
- **Revision of Campaign IV:** under tight memory in the class-incremental setting, hard protection *plus* a small buffer beats replay alone (+0.10), and is the best overall at the largest budget (0.603). Replay alone remains best in the domain-incremental setting.
- **Negative:** prioritising high-loss examples for replay is worse than random selection at every budget.

## RECURSION across dynamics classes (20 seeds): **completed**
- **Recurrent rollout helps** on oscillatory and plastic/associative dynamics: oscillator 0.068 vs linear 0.616; associative 0.048 vs 0.623.
- **No gain on smooth/linear systems:** every model, linear included, is about 0.
- **Catastrophic on discontinuous and spiking systems** for the free-running host: register 7.9, automaton 7.0, LIF 7.9 vs about 0.3 linear. Scheduled sampling removes the blow-up but adds no accuracy.
- **Worse on chaotic** (0.709 vs AR(2) 0.503); **equal failure on non-stationary** dynamics.
- **The validation gate** (choose host / linear / scheduled / AR(2) on an independent drive) avoids every blow-up and is within 0.03 of the best fixed model except on plastic (+0.108).
- **Closed loop:** confidence gating ≈ hold on RMS (0.304 vs 0.295) with a lower peak (1.53 vs 1.78); pure prediction is worse (0.556).

## SUPERMIX v93 on frozen unseen levels: **v93 completed; v89 re-queued** (a path bug overwrote its first output)
| Level | A familiar generators | B new parameter ranges | C new phrasings | D new families | E compositional |
|---|---|---|---|---|---|
| v93 | 0.898 | **0.008** | **0.167** | **0.000** | **0.000** |

- **v93's competence is confined to its training generators.** It does not transfer to new number ranges, wording, task families or compositions. This is memorisation-like within-generator skill, not general arithmetic.
- The v89 comparison and the CNS-off scoring are pending.

## SUPERMIX factorial: legs 1 partially succeeded
- **Arms A and C crashed** on a v89 vocabulary mismatch. **Fixed:** vocabulary extension is now applied to all arms.
- **B and D reached 250 steps,** then the continuation lookup failed (it opened the wrong database). **Fixed.**
- **Interim, one seed:** dev loss at 250 steps is B (v89 architecture, v93 data) 1.007 vs D (v93 architecture, v93 data) 0.612. The architecture may matter during *training* even though CNS gates are inert at inference. Not a conclusion until A and C reach the same milestone.
- Legs 2 of all arms are queued.

## Simulators: generic diagnostic completed for 15 pages
- **Numerical state evolves:** Bio-experiments, Bot-research-lab, Combined-Agents, Ecosystem-Simulator, plant-ecosystem-sim.
- **Static readouts** (visual-only, or waiting for user input): 10 pages.
- **No non-finite values** anywhere. NeuroFusion-Reactor logs 2 page errors.
- **Same-seed irreproducibility** (wall-clock dependence) in Arm-Nerve, Bot-research-lab, Combined-Agents, Ecosystem-Simulator and ProteinFolding.

**EnviroGen:**
- The plant count is fixed by construction in every run.
- "boom_bust_collapse" does not collapse (29.9 ± 2.3 bots on 20 seeds).
- "stable" saturates at about 280–300 bots, stable to 10× the horizon.
- dt convergence is about first order for bots, but plant biomass is not converged at dt = 1 (≈ 4 % change per halving).

## Infrastructure incidents (recorded)
- **Silent worker death at 23:32 on 1 December.** The likely cause is a launch tied to a terminal session. It is now launched via the scheduled task.
- **PC shutdown 15:10–18:32 on 2 December.** The logon-start instance hung and blocked the watchdog (no time limit). **Fixed:** task ExecutionTimeLimit set to 5 minutes; a 30-minute duplicate-safe watchdog trigger was added.

---

# Update 2026-12-02 evening

## Evo-OMEGA confirmatory (preregistered, 16 seed pairs, 0 failed runs): **completed, null**
| Primary contrast (adaptation_recovery_ratio) | Δ | 95 % CI | + / n | Holm p |
|---|---|---|---|---|
| gen_001: evolution+learning − evolution only | −0.0005 | [−0.014, +0.012] | 6/16 | 1 |
| gen_002: modular − random connectome | −0.0019 | [−0.015, +0.010] | 5/16 | 1 |
| gen_003: lesion+repair − lesion, no repair | −0.0035 | [−0.008, +0.001] | 1/16 | 1 |

- Secondary endpoint (survival fraction): all n.s.
- The Campaign III "supported" tool labels are **not confirmed**. `EVO_OMEGA_CONFIRMATORY.json`.

## ONEIRIS: prediction vs decision utility: **completed**
- **Training longer doesn't help decisions.** 15 checkpoints (5 seeds × 600/1200/2400 updates), 8 unseen arenas: imagined planning succeeds 64.5 / 71.0 / 68.8 %; the reactive greedy policy succeeds **100 %** at every stage; the oracle (true dynamics, same lookahead) 93 %.
- **The planner itself is the bottleneck.** Even with perfect dynamics, the native 3-step hold-action lookahead loses to reactive control.
- **Training horizon** (matched 1,200 updates, 5 seeds), comparing horizon 1 / 4 / 8:
  - final drift 1.43 / 0.58 / **0.39**;
  - last-step error 1.21 / 0.23 / **0.10**;
  - one-step error 0.0014 / 0.0019 / 0.0034;
  - planning success 10 / 72 / **90 %** (reactive 100 %).

  Multi-step training objectives fix long-horizon drift, which was Campaign IV's open problem, at about 4× the training time. Planning still does not beat reactive control.

## Replications: **completed**
| Repository | Result |
|---|---|
| CausalTrace-Lab (seed 7777) | Guard − composer +3.92 [2.60, 4.85], 9/10 (C-III: +2.41 [0.73, 3.99], 6/10). **Replicated, stronger.** |
| supermix-archimedes (sample seed 3030) | All grafts off +0.0030 [0.0016, 0.0044]; fly core off 0.000. **Replicated.** |
| SONAPSE-FRACTAL (worlds 10–19) | Gathered 0 in every arm; default ≈ random topology ≈ no plasticity on reward/survival. **Null replicated.** |
| HYPERION-20 | Byte-identical to Campaign III. **Deterministic reproduction** (independent panel impossible: hard-coded seed). |
| SUPERMIX v93 CNS-off on unseen levels | A 0.898, B 0.008, C 0.150, D 0, E 0: identical to v93. CNS hemispheres inert out-of-distribution too. |

## GenesisEngine multi-generation (6 seeds × 3 arms, 20 generations, frozen held-out foraging): **completed, selection not supported**
Mean food eaten on two frozen held-out worlds (generation 1 → 20): genetic 21.6 → 59.9; plastic 24.3 → 75.8; **shuffled reward 25.1 → 75.4**.
- Every arm improves on all 6 seeds (sign test p = 0.031 each), but shuffled reward improves as much as true-reward selection: genetic beats shuffled on only 1/6 seeds (p = 0.22) and plastic on 2/6 (p = 0.69).
- The gain is therefore not driven by reward-based selection; it is consistent with a generic effect of the reproduction/mutation process or of lineage turnover in this engine. Survival stays ≈ 0.93–0.97 in all arms; no extinctions.

## SONAPSE-SYMBIOSIS native primary (5 seeds, Holm across 9 preregistered tests): **completed**
- Supported: teacher transfer and permanent graft keep the gain after disconnection, where a temporary tool does not (H1a +0.34, p_holm 0.002; H1b +0.30, p_holm 0.029); teacher transfer beats isolated training (H1c +0.13, p_holm 0.038); learned router beats a hand-written rule router (H4b +0.14, p_holm 0.017).
- Not supported: learned latent vs text communication (H2), synergy over standalone distillation (H3a/H3b), six cooperating mini-brains vs a matched monolith (H4a, diff −0.002), shared vs independent plasticity (H4c).

## SONAPSE-SPECTRA primary with the original external datasets (5 seeds, 315 runs, Holm across 10 tests): **completed, accuracy claims null**
- 2 of 10 tests are nominally significant, neither an accuracy gain: H5 (learned routing sends ~49 % fewer bits/step, p_holm 0.0003) is a bandwidth property by construction, with no matching accuracy gain (H1 adaptive mixer is *worse* than matched vector, −0.021 MSE); H3 (real larval connectome vs degree-preserving rewired null) is significant but the difference is 0.0001 MSE in favour of the *null*.
- Phase-spectral vs scalar on held-out PDB proteins (H7a) and 3-D meshes (H7b), magnetic signed Laplacian (H2), compartmented 3-D/4-D (H4a/H4b) and causal rewiring (H6): all null.

## SUPERMIX v89 vs v93 on the frozen unseen levels (685 problems, paired McNemar): **completed**
| Level | v89 | v93 | only v93 right | only v89 right | p |
|---|---|---|---|---|---|
| A (in-family, new numbers) | 0.707 | 0.898 | 42 | 3 | < 1e-9 |
| B | 0.008 | 0.008 | 0 | 0 | 1 |
| C | 0.125 | 0.167 | 6 | 1 | 0.125 |
| D | 0.014 | 0.000 | 0 | 2 | 0.5 |
| E | 0 | 0 | 0 | 0 | 1 |
v93's advantage is real but confined to Level A; neither model generalises to unseen generators or compositions (B–E). Attribution to architecture vs corpus waits for the factorial.

## Constrained-replay continual learning: seed 8 completed (now 10/10 seeds)
Ordering unchanged with 10 seeds (mean over budgets): split: hard mask + raw 0.566 > soft anchor + raw 0.548 > raw 0.496 > generative 0.429 > compressed 0.411 > prioritised 0.362 > none 0.185; permuted: raw 0.708 > generative 0.676 > hard mask + raw 0.649. Prioritised replay is still worse than random replay in both settings.

## SUPERMIX factorial: 250-step milestone reached by all four arms (one seed; direction only)
Dev loss at step 250 (dev split of each arm's own corpus, so compare within corpus only): v89 corpus: A (v89 arch) 0.409 vs C (v93 arch) 0.332; v93 corpus: B (v89 arch) 1.007 vs D (v93 arch) 0.612. The v93 architecture fits faster on both corpora. B and D have also reached 500 steps (0.338, 0.258). No accuracy evaluation yet (first at step 1000). The third legs stopped by the 4 h/day factorial share and resume tomorrow.

## SUPERMIX factorial: first accuracy milestone (step 1000, all four arms; one seed, 205 held-out problems)
| | v89 corpus | v93 corpus | corpus effect |
|---|---|---|---|
| v89 architecture | A 0.67 | B 0.82 | +0.15 |
| v93 architecture | C 0.69 | D 0.80 | +0.11 |
| architecture effect | +0.02 | −0.02 | |
- **At matched training (1000 steps), the v89→v93 accuracy gain comes from the v93 training corpus, not from the v93 architecture** (born experts, connectome core, neurogenesis). The architecture effect is within ±0.02, inside the ~±0.03 sampling error for 205 problems; the corpus effect is ~5× that.
- Step 2000 (A, B, C so far): A 0.63, B 0.81, C 0.61: same pattern; the v89-corpus arms do not improve between 1000 and 2000 steps.
- Caveats: one seed; selection-set accuracy, not the frozen Level A–E sets (those are scored when arms finish); D has not reached 2000 yet.

### Factorial update (5 Dec): v93 architecture degrades on the v89 corpus
Accuracy by step (205 problems): A (v89 arch, v89 corpus) 0.67 → 0.63 (1000 → 2000; stopped at 2500); **C (v93 arch, v89 corpus) 0.69 → 0.61 → 0.40 → 0.23** (1000 → 4000) while its dev loss keeps falling (0.236 → 0.208); B (v89 arch, v93 corpus) 0.82 → 0.81 → 0.86 at 4000; D 0.80 at 1000.
- In C, generation accuracy and likelihood diverge: the model fits the text better while answering worse. The drops coincide with the v93 growth events every 1000 steps (neurogenesis log), so the growth mechanism is the leading suspect; checking it needs D's 2000–4000 points (same architecture, v93 corpus) and a frozen-set rescoring of C's selected vs latest checkpoint.
- Paused 5 Dec: free disk 12.2 GiB < 15 GiB floor (Windows Update cache 7.8 GB), all four next legs deferred.

## Factorial update, 9 Dec 2026: C complete; A also declines

Probe accuracy (205 problems) by step:

| Arm | Arch / corpus | 1000 | 2000 | 3000 | 4000 | 5000 | 6000 | 7000 | 8000 |
|---|---|---|---|---|---|---|---|---|---|
| A | v89 / v89 | 0.67 | 0.63 | 0.52 | | | | | |
| B | v89 / v93 | 0.82 | 0.81 | 0.85 | 0.86 | 0.86 | 0.87 | | |
| C | v93 / v89 | 0.69 | 0.61 | 0.40 | 0.23 | 0.17 | 0.13 | 0.10 | 0.12 |
| D | v93 / v93 | 0.80 | 0.78 | | | | | | |

C finished at step 8000. Its selected checkpoint is step 1000 (0.69), chosen on accuracy; dev loss kept improving throughout, so loss-based selection would have picked the collapsed model.

A, which has the v89 architecture, now also declines on the v89 corpus (0.67 to 0.52 by step 3000). The collapse therefore tracks the **v89 corpus**, not v93 growth events as suggested on 5 Dec; the v93 architecture appears to make it faster. Both v93-corpus arms are stable. Interim: the corpus effect grows with training; the architecture effect is a corpus × architecture interaction on decline speed. Confirmation waits on A and D reaching step 8000.
