# Campaign III — controlled follow-up results

Seven preregistered follow-ups from `NEXT_GENERATION_RESEARCH_HYPOTHESES.md` ran on the persistent NEXUS worker (45 jobs, 2026-11-29). Each driver pins the original repository commit and refuses to run on a mismatch. All arms within a seed share initialisation, data and budget. Seed panels are new and disjoint from every archived panel. Primary endpoints were fixed in the driver docstrings before any panel seed ran; development used throwaway seeds (1, 3, 5–7, 9). Intervals are seed-paired 95 % percentile bootstraps (10,000 resamples). Raw per-seed outputs, learning curves and receipts are in `campaign_iii/` of the NEXUS-CROSSRESEARCH dataset [raw][R]. All contrasts are in `effects.json` [E].

**Evidence labels.** *Validated* means a prespecified primary endpoint whose interval excludes zero on a fresh seed panel. *Replicated negative* means a prespecified primary with no benefit, replicated across conditions. *Preliminary* means fewer seeds, an off-protocol endpoint, or a known design limitation. *Diagnostic* means software/accounting evidence, not a capability claim.

## Results

| Study | Panel | Primary endpoint (treatment − control) | Result | Label |
|---|---|---|---|---|
| M1 Memory protection across 4 task families × 8 tasks (SONAPSE substrate) | seeds 90001–90008 | mean old-task MSE, importance mask − equal-count random mask | **−0.0372** [−0.0420, −0.0327] | Validated |
| S1 Expert specialisation without domain markers (SUPERMIX) | seeds 85001–85012 | unseen-generator accuracy, markers removed, learned gate − dense replay | **−0.0328** [−0.0461, −0.0193] | Validated (negative) |
| O1 ONEIRIS independent continuation | seeds 86001–86008 | held-out frame MSE, step 600 − step 300 | **−0.0070** [−0.0072, −0.0067] | Validated |
| P1 Poseidon AURA / CHIMERA vs frozen Tidal core | 32 new worlds × scarcity 1, 2, 3, 4 | survival, extension − core | AURA 0.000 at all levels; CHIMERA 0.000, 0.000, −0.031, −0.031 | Replicated negative |
| T1 Tether under correlated specialist failure | seeds 88001–88008, new digit split (data_seed 2718) | accuracy under soft double failure, Tether − IIT | **+0.230** [+0.163, +0.296] | Validated |
| G1 GenesisEngine plastic vs genetic-only vs shuffled reward | world seeds 89001–89008 | frozen held-out food per organism, plastic − genetic / plastic − shuffled | −0.39 [−1.19, +0.41] / +0.02 [−0.63, +0.68] | No detectable effect (preliminary, see limits) |
| R1 SPECTRA / SYMBIOSIS protocol repair | native panels (SYMB 11, 29; SPECTRA 101–505) | completion + agreement with archived results on the same revision | all 3 completed; SPECTRA primary 315/315 runs | Diagnostic + replication |

### M1 Memory protection

Across the four families (roll, permutation, XOR, projection), the importance mask beat the equal-count random mask on old-task MSE in every family. It also beat no protection (−0.0440 [−0.0492, −0.0388]). Forgetting fell by −0.0379 [−0.0427, −0.0333]. It cost new-task error: +0.0040 [+0.0031, +0.0051] vs random.

**Contradicting the ranking:** a soft importance-weighted anchor (EWC-style), using the *same* importance estimate, retained better than the hard mask at both prespecified strengths. Importance minus EWC λ=4 on old-task MSE was +0.0394 [+0.0325, +0.0462], and minus λ=40 was +0.0414 [+0.0338, +0.0494]. But EWC learned the newest task much worse: last-task MSE, importance minus λ=4, was −0.034 [−0.044, −0.025]. The hard mask is therefore one point on a retention/plasticity trade-off. It is not the best retention method. The useful discovery is the *importance estimate*; the hard lock is a choice of operating point.

### S1 Specialisation without markers

With markers intact, routing on the true domains replicated its clean advantage (+0.0622 [+0.042, +0.084] on unseen generators). Neither unsupervised k-means (−0.0534) nor the learned soft gate (−0.0456) found the domains. Route/domain normalised mutual information was 0.018 and 0.104, against 1.0 for true routing. With markers removed, every routing arm lost to dense replay on unseen generators by about 3 points, and NMI fell to about 0.01 for all arms. **The routing benefit is entirely a consequence of privileged domain markers.** Promotion of routing is rejected until a router discovers structure without them.

### O1 ONEIRIS continuation

For all 8 seeds, the native resume path reproduced uninterrupted training bit-exactly. The model-tensor and Adam-state SHA-256 matched at 180, 300 and 600 updates, and native checkpoint step counters equalled the requested steps. All 8 final model hashes were distinct. This resolves the Campaign II finding that four "replicates" were one tensor state. Further training improved held-out sequences, not only training loss. From 300 to 600 updates:

- frame MSE fell by −0.0070;
- position MSE fell by −0.0103 [−0.0132, −0.0076];
- terminal drift fell by −0.0412 [−0.0538, −0.0280];
- 12-step last error fell by −0.0342 [−0.0423, −0.0270].

Each segment improved by a similar amount: no plateau has appeared by 600 updates, so longer continuation is justified. Closed-loop planning utility was **not** tested.

### P1 Poseidon

The core survived 100 % of worlds at scarcity 1–3 and 96.9 % at scarcity 4. Neither extension ever rescued a world the core lost. Both reduced return at every scarcity: AURA by −0.37 to −0.62 and CHIMERA by −0.60 to −0.69, all intervals excluding zero. CHIMERA used twice the core inference calls. The core checkpoint hash was identical before and after every run. Together with the two archived suites, there is now no condition in which either controller helps. **Reject both as general controllers.** A specific failure regime would have to be found first.

### T1 Tether

On a new digit partition and new receiver seeds, Tether beat IIT under every double failure:

- soft (plausible wrong posteriors): +0.230;
- native fabricated: +0.140 [+0.082, +0.208].

There was no clean-data cost: held-out independent −0.0002 [−0.0044, +0.0037]. Under single damage the effect was null (+0.003). Under three-expert common-mode failure both arms scored 0. Native `damage_two` already reports the same wrong class from both experts in about 98 % of rows, so the "forced correlation" arm is identical to it and adds no information. **Promote Tether to the top tier.** It replicates across splits and seeds, has no clean cost, and its limit (total common-mode failure) is sharply identified. Not established: wall-clock or FLOP parity. The extra effect/invariance terms are not FLOP-matched.

### G1 GenesisEngine

From identical 36-organism starts, 600 ecological ticks per arm, frozen controllers in two unseen mirrored worlds:

- reward plasticity did not improve foraging over genetic-only (−0.39 [−1.19, +0.41]);
- plasticity was no better than shuffled reward (+0.02 [−0.63, +0.68]);
- keeping plasticity on in the unseen worlds changed nothing (plastic − genetic −0.46).

**Limit:** populations reached only generation 1–2 in 600 ticks, so "genetic-only" is close to "founders only". This study measures within-life plasticity, not evolution. One world (89002) was rerun after Modern Standby inflated its wall time; the rerun was byte-identical.

### R1 Native protocol repair

All three Campaign II failures completed under the corrected launcher: no help probe, fresh output paths, every result file hashed.

- **SPECTRA primary** produced all 315 seed runs in 577 s. Six of ten preregistered hypothesis tests reproduce the archived summary *to every digit*: H1, H1b, H4a, H4b, H5, H6 and H7b. The connectome tests (H2/H3: 0.2649 vs archived 0.2664) and the PDB test (H7a: 0.160 vs 0.394 rad) differ because `--offline` substitutes fallback data. **Offline reruns cannot validate H2, H3 or H7a.**
- **SYMBIOSIS pilot**: connected communication 0.68–0.69 accuracy vs 0.36 isolated, collapsing to 0.23 after disconnection. Teacher transfer (0.52), graft (0.48) and standalone distillation (0.53) retain more. Native retention falls to 0.40 under joint plasticity.
- Neither protocol emits a native step counter; both are recorded as `absent`, not inferred.

## Accounting and integrity corrections (diagnostic)

- The original-repo adapter recorded `max(1, …)` steps for any successful process. It now records 0 plus a `native_counter_absent` flag [adapter fix in `nexus_research/adapters.py`; local, outside version control].
- Re-derived archive total: **183,150** verified native steps out of 191,641 recorded. Excluded: 61 placeholder records, and 8,430 steps written by the Campaign II launcher from *requested* budgets [native-step-accounting CSV][A].
- Campaign II HF archive: 79/79 files content-verified (LFS SHA-256 or git-blob SHA-1) at commit `89d5058` [hf-verification][V].
- Campaign III compute: 11,725 s measured, 5,324 s useful (6,401 s standby inflation excluded). Units are reported per study and never summed across units [compute accounting][CA].

[R]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/tree/main/campaign_iii
[E]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/main/campaign_iii/effects.json
[A]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/main/campaign_iii/native-step-accounting-pre-campaign-iii.csv
[V]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/main/campaign_iii/hf-verification-campaign_ii.json
[CA]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/main/campaign_iii/NATIVE_COMPUTE_ACCOUNTING.json
