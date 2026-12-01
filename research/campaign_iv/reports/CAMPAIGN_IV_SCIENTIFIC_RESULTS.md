# NEXUS Campaign IV — Research Depth and Longitudinal Validation (interim, 2026-12-01)

Raw outputs: `data/workspaces/c4_*`; summaries: `CAMPAIGN_IV_RESULTS.json`; drivers: `SONAPSE-central/research/campaign_iv/`, `SUPERMIX-central/research/campaign_iv/`.
Statistics: paired by seed; bootstrap 95% CIs; two-sided sign tests (n = 5 seeds has a p floor of 0.0625 and is reported as such).

## 1. Historical evidence completeness (174 repositories)
`EVIDENCE_COMPLETENESS_AUDIT.{json,csv}`, `RECOVERED_EVIDENCE.json`
- Remote trees of every repository were classified (papers, result files, checkpoints, HF references) and compared with the archive.
- Before recovery: 14 complete, 44 incomplete collection (537 files), 116 with no historical data in the repository.
- Recovered 458 files (230 MB, 40 repositories, 0 fetch failures); 55 excluded as non-evidence (build/agent logs, UI state); 4 files > 25 MB recorded by reference.
- Distinction now explicit: "no historical data" = nothing evidence-bearing exists remotely; it is not inferred from source inspection.

## 2. SUPERMIX v89 → v93: source of the +18-point gain
Paired per-problem results on the Campaign III seed-4242 panel (210 novel problems):

| | families v89 was trained on (155) | families first added in v93's corpus (55) |
|---|---|---|
| v89 | 146 | 1 |
| v91 control | 147 | 1 |
| v93 | **146** | **41** |

- The entire gain is on 11 task families that v93's corpus (`build_v93_corpus.py`) newly added from the same generators the benchmark uses; on families v89 already knew, v93 is identical to v89.
- Attribution: **training-data coverage**, not neurogenesis / CNS hemispheres / layer growth. No architectural mechanism shows any gain on already-trained families.
- Pending (running): v93 with the CNS core gate zeroed (native `v91_analysis.gate_off_checkpoint`) on the same panel; v89 and v93 on an independent seed-5151 panel. A full causal isolation (v89 architecture warm-started on the v93 mix) needs ~19.5 h of training per arm and is not yet scheduled.

## 3. ONEIRIS long continuation (5 seeds, native resume 600 → 1200 → 2400; fresh matched-budget controls)
- One-step prediction error falls at every stage: 1200−600 −0.00035 [−0.00047, −0.00024]; 2400−1200 −0.00025 [−0.00029, −0.00022]; 5/5 seeds each (p = 0.0625, floor).
- Continued@2400 beats fresh training given the same marginal budget (fresh@1200) on one-step error: −0.00034 [−0.00045, −0.00026], 5/5.
- Frame MSE plateaus after 1200: 2400−1200 −0.00022 [−0.00051, +0.00006].
- Long-horizon drift / last-step error: no consistent improvement.
- Stopping criterion: 1200 updates for frame-level accuracy; further training improves only one-step error.

## 4. Memory protection: retention–plasticity frontier
**Synthetic substrate** (exact reproduction of Campaign III's arms at shared settings; 10 seeds × 4 task families × 22 settings):
- Pareto-optimal: replay 0.5, replay 0.25, replay 0.1, hard 0.04 + replay 0.1, hard 0.02, none.
- Soft importance-weighted anchoring is dominated at every λ (0.5–100): it never buys retention as cheaply as replay.

**Real data** (sklearn UCI digits, 10 seeds, no download):
- Split (class-incremental): replay 0.5 raises final accuracy from 0.185 to 0.544 (10/10). Hard mask 0.2 gives the best old-task retention (0.629) but plasticity falls to 0.70. Soft anchors do nothing at λ ≤ 10.
- Permuted (domain-incremental): replay 0.5 0.561 → 0.744 (10/10); soft λ = 1 +0.062 (10/10).
- λ ≥ 100 diverges numerically with this step size; flagged as a setup limit, not counted against the mechanism.
- Ranking: **experience replay > hard protection > soft anchoring**.

## 5. Tether + FAULTLINE combined (8 seeds, new data partition 3141)
Pool: 3 IIT + 3 Tether native receivers; FAULTLINE `select_panel` calibrated on validation images only.
- **Tether is the active ingredient.** Single Tether vs single IIT: worst recoverable condition +11.9 points [7.6, 16.5]; mean accuracy +2.2 points; 8/8 seeds, p = 0.008.
- 3-Tether ensemble vs 3-IIT ensemble: +14.3 points [9.0, 19.8], 8/8.
- FAULTLINE selection adds nothing over a Tether ensemble (−0.05 points [−0.2, +0.1]). It picks Tether members; joint and accuracy policies are identical.
- Conventional IIT ensembling does not help under correlated failure (−2.4 points [−6.1, +0.5]).
- Recovery under two-expert failure: Tether 0.997 vs IIT 0.861. Calibration (ECE ≈ 0.20) does not differ.
- Damage-common (all experts emit the same fabricated class) is unrecoverable by every system (~0.2%) and is reported separately.

## 6. Deterministic simulators
- **NeuroPulse-CableLab** (native buttons only):
  - Self-tests pass 10/10.
  - RK4 empirical order 4.00 for dt 0.04 → 0.005 ms in the spiking regime, matching theory.
  - **Defect:** the dt slider quantises to 0.001 ms, and the built-in convergence check compares runs whose end times differ when 30 ms / dt is not an integer (dt 0.0025 → 0.003), inflating the reported error about 10⁴-fold.
- The remaining 28 simulators and the 28 single-run seed panels have not been run yet.

---

# Update 2 (2026-12-01, continuation)

## 2b. SUPERMIX v93: controlled ablations (all three outstanding scorings complete, plus two added)
`SUPERMIX_V93_ATTRIBUTION.json`; raw replies, native receipts and checkpoint hashes in `data/workspaces/c4_v93/`.
- **Partial ablation is not enough.** The repository's own `gate_off_checkpoint` zeroes only `cns_core.gate`. v93 also has `extra_gates.0/1` and a large `thinking_gate` (mean |g| 0.46). The full ablation zeroes all four, matching the trainer's own "every write site and the thinking bond shut".

| Comparison | Panel | All | Old families (155) | New families (55) | Identical replies |
|---|---|---|---|---|---|
| v93 vs main-gate-off | 4242 | 0.890 vs 0.890 | 0.942 / 0.942 | 0.745 / 0.745 | 209/210 |
| v93 vs **all CNS gates off** | 4242 | 0.890 vs 0.890 | 0.942 / 0.942 | 0.745 / 0.745 | 209/210 |
| v93 vs **all CNS gates off** | 5151 | 0.871 vs 0.867 | 0.916 / 0.916 | 0.745 / 0.727 (1 discordant) | 209/210 |
| v89 vs v93 | 5151 (independent) | 0.705 vs 0.871, p < 1e-9 | 0.935 vs 0.916 (5 vs 2, p = 0.45) | **0.055 vs 0.745** (0 vs 38) | — |

- **Conclusion.** The fly-connectome hemispheres are inert at inference. The v89 → v93 gain replicates on an independent panel and is confined to the families newly added to the training data.
- **Not yet tested** (so neurogenesis is not declared null):
  - expert births and the appended 6th layer;
  - the causal data-only control (v89 architecture warm-started on the v93 mix, about 19.5 h).
- **Not an unseen-generator test.** All panel families come from generators used in training, which leaves an external-generator evaluation open.

## 1b. Evidence reconciliation: all 174 repositories (`EVIDENCE_RECONCILIATION.json`)
- **Final dispositions:**
  - complete: 46
  - complete with listed exclusions: 12
  - complete by immutable reference: 3 (release binaries only: Envo-agent-os OS image, Octo-browse and OpenCad installers)
  - no evidence found after an exhaustive search: 113 (default tree, every branch, every release, HF name match)
  - incomplete: **0**
- **Defect found and fixed.** 66 "recovered" Supermix files were Git LFS pointer stubs. All 66 were re-fetched through the LFS media endpoint, and each sha256 matched its pointer oid (45.8 MB).
- **The four oversize Poseidon raw results (≈ 30 MB each)** are now archived in full, not only by reference.
- **The 55 excluded files** are listed per repository: build/configure logs, agent GUI logs, and web-game UI state.
- **Archived to programme banks, hash-verified:**
  - SUPERMIX-EVIDENCE 305/305
  - SONAPSE-EVIDENCE 75/75
  - NEXUS-CROSSRESEARCH 82/82
  - NEXUS-RESEARCH-PAPERS 99/99

## 6b. NeuroPulse-CableLab timestep fix (verified, not yet published to the lab repository)
- **Change.** `isolatedCableExperiment` now integrates to exactly `settle + measure` with `h = (settle+measure)/ceil((settle+measure)/h_requested)`, and reports `requestedDt` alongside `dt` (5 lines).
- **No regression.** All 10 self-tests pass, with no console errors. At dt values that divide the horizon, results are bit-identical to the original.
- **Previously broken case.** At slider dt 0.003, the error falls from 3.6e-4 to 2.0e-9 mV, in line with fourth-order RK4.

## Completion gates (exact counts at 2026-12-01 ~10:00)

| Gate | Completed | Running | Pending | Blocked | Inapplicable |
|---|---|---|---|---|---|
| 1 Evidence recovery (174) | 174 reconciled | 0 | 0 | 0 | — |
| 2 SUPERMIX scorings (3 + 2 added) | 5 | 0 | 0 | 0 | — |
| 3 Single-run replication panels (28) | 6 genuine | 1 | 9 queued + 12 not yet designed | 0 | — |
| 4 Depth assessment (62) | 62 assessed; **0 meet all six criteria** | — | gaps: stopping rule 56, extended training 53, longitudinal 51, replication 39, held-out 39, baseline 10 | — | — |
| 5 Deterministic simulators (29) | 2 studied (NeuroPulse, Interactive-heart); 2 documented inapplicable (Num-Network: 1 data row; Adaptive-Brain-Stim-Lab: docs only) | 25 (protocol sweep + EnviroGen study) | 0 | 0 | 2 |
| 6 Extended/longitudinal | ONEIRIS 2400, memory frontier, real-digits CL, Tether+FAULTLINE | — | GenesisEngine, Evo-OMEGA ≥ 12 seeds, RECURSION, SYMBIOSIS, SPECTRA online, LATTICE | 0 | — |
| 7 Remote integrity | all new uploads hash-verified (70 + 561) | — | — | 0 | — |
| 8 Rankings | revised (`BEST_SUPPORTED_MECHANISMS.md`) | — | — | — | — |

**Campaign IV is not complete.** Gates 3, 4, 5 and 6 have running or pending work.
