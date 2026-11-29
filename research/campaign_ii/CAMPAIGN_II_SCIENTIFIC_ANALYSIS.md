# Campaign II scientific analysis

## What changed

Selective protection reduced interference under a fixed update budget. Marked-domain prototype routing improved held-out classification but relied on explicit context structure. Independent testing shows much weaker evidence for indefinitely extending training or stacking mechanisms. The longitudinal batch was particularly poor at recording what each architecture actually learned. The strongest comparisons came from factorial arms, archived native studies and fresh controlled follow-ups. [paired seed differences][P] [factorial study code][AS] [prototype study code][CS] [run ledger][J]

## Evidence and denominator

The frozen, pre-follow-up census contains **1,875 manifests, 544 distinct checkpoint SHA-256 values, 3,542 curve rows across 184 experiments, and exactly 150,041 recorded steps**. All 544 local checkpoint files matched their catalogue hashes. The original archive has 1,506 historical import records and 31 document-table records. The historical file index inventories 1,848 raw files, preserving differently hashed files that share a basename. The 31 linked source documents were retrieved; 203 manifests supplied no raw-artifact reference. Some have database curves or metrics. Where an invocation emitted no retained native receipt, the historical endpoint cannot be reconstructed from its process status. [frozen manifests][M] [raw curves][L] [checkpoint hash audit][CK] [historical artifact index][I] [original table sources][D]

Study I comprises 40 controlled ablation runs of 600 updates, five seeds per arm. Studies II-A/B/C comprise 80, 48 and 16 runs at 800 updates. These 184 runs account for 139,200 recorded updates. The 24-job longitudinal queue is a distinct cohort with 21 completed and three failed. Other records include reference baselines, HTML diagnostics, native scripts, earlier verification attempts and historical imports. The accompanying ledger identifies each record by ID, revision, protocol, nominal seed and artifact references. [budget ledger][AC] [run ledger][J]

## Step accounting and stopping

| Work | Recorded or requested budget | Interpretation |
|---|---|---|
| Studies I and II-A/B/C | 24,000 + 64,000 + 38,400 + 12,800 = 139,200 updates | Bounded protocols reached their fixed endpoints. Extra post-hoc updates would change these comparisons. |
| Final 24 native jobs | 21 recorded steps, 2,804.778 reported seconds | The adapter [original adapter][AD] defaults to one for a successful process without top-level steps or epochs. Failure-handler durations are absent for the three probe exceptions. |
| Histories and table imports | 1,537 records, zero counted steps | Historical observations often omit training exposure. A zero in this ledger is not evidence of zero work. |
| Labelled continuation | ONEIRIS requested 600, observed 300. Aether requested 80, observed pilot fields of 40. | Unverified configuration application or continuation. Training may have ended naturally under a shorter effective config. |
| GenesisEngine | Per world: 6,000 simulated ticks plus 4,000 requested continuation ticks | Wall time and successful exit cannot establish the final native tick. These units differ from optimizer updates. |
| Worker limits | 8 h configured daily cap. [resource profile][CFG] At queue exhaustion heartbeat recorded 4,309 s, 17.35 GiB free and waiting for queue. | No evidence that the daily or disk limit stopped these 24 jobs. The cap is an upper bound. |

The frozen budget ledger totals 6,964.115 reported seconds. Some early verification jobs were explicitly assigned estimates of 120 or 200 steps after a one-step return. Historical and longitudinal counters therefore err in both directions. The original commissioning message specifies an initial **eight-hour aggregate compute budget**. The 24-job batch accounts for 46 min 45 s of recorded runtime, 9.74% of eight hours. Counting the three controlled Campaign II studies as well brings these identifiable cohorts to 50 min 52 s (10.60%). The ledger's 1 h 56 min across all historical and campaign protocols has a different denominator. Queue polling, acquisition, failed probes and unreported historical compute prevent an exact CPU-hour reconciliation. Earlier guidance described typical 8–24 h longitudinal runs; the actual final queue used short bounded entry points with minute-scale timeouts. Even without the instrumentation losses, the queue was under-scheduled for an eight-hour investigation. No common step target is specified by this budget. [commissioned budget][BUD] [budget ledger][AC] [queue definition][Q] [frozen manifests][M]

## Every project in the longitudinal batch

| Project and jobs | Recovered evidence | Scientific interpretation |
|---|---|---|
| SYMBIOSIS, 2 | Pilot help probe failed; primary script exited with empty metrics. | Use historical disconnected-transfer arms for efficacy. No new comparison. [SYMBIOSIS paper][S] [original failure records][X] |
| SPECTRA, 2 | Pilot and primary probes timed out. | Both pre-outcome. Historical matched-bandwidth and computation controls remain available. [SPECTRA primary results][GS] [original failure records][X] |
| sonapse-evo, 1 | run_all.py exited; outcome map empty. | The historical 5-seed replay comparison gives identical efficiency. No extension signal. [sonapse-evo paired assays][Y] |
| Sonapse-LAB, 2 | Calibration audits, seeds 137 and 256; no metrics or checkpoints. | Diagnostic scripts provide no budget–performance curve. [planning returns][LAB] |
| ONEIRIS, 4 | Four step-300 losses equal 0.02422845. All model and Adam arrays match across the four SCX files. Previous 180-update verification produced three distinct losses. | The final four are one effective tensor state. Differences between 180 and 300 mix seeds/configurations and contain no held-out score. [model and optimizer hashes][T] [frozen manifests][M] |
| Aether, 3 | Outer seed pairs and 80 updates requested, flattened results expose seed 47 and 40 updates. Native archived pilot compares against six controllers. | Cannot count three independent replications or confirm a longer training curve. [Aether pilot][E] |
| Tether, 5 | Explicit seeds 104–108 and 400 receiver steps; no phase override. Damage and held-out fields survived under flattened row keys. | Distinct receiver seeds on a shared digit split; historical confirmation used overlapping seeds. Qualified damage-specific result, no extension evidence. [Tether confirmation][H] |
| Poseidon, 2 | AURA and CHIMERA invoked experiment-definition modules with empty result maps. | New CLI follow-ups used the published core, 8 matched episode seeds starting at 8930001, 64-step cap, scarcity 0.5. AURA survived 7/8 vs policy 8/8, mean reward 5.056 vs 6.523. CHIMERA survived 6/8 vs core 8/8, reward 4.266 vs 6.523. Each runtime receipt verified. These evaluate controllers on one frozen core, with no training replication. [AURA episode receipt][U] [CHIMERA episode receipt][V] |
| GenesisEngine, 2 | Two seeded 36-organism worlds; no captured native outcome, final population, replay digest or checkpoint reference. | Completion does not resolve adaptation. Use paired genetic-only/learning arms and unseen evaluation worlds. [queue definition][Q] |

All 24 individual IDs, config overrides, pre-commands, exit classifications, endpoint dictionaries and selected checkpoint references are in the frozen manifest export. Earlier Campaign II attempts include CORTEX-ECCNR (missing pilot entrypoint), sonapse-evo (240-second timeout) and Sonapse-LAB (invalid extra argument). The five earlier failed original invocations must not be added to the three in the final batch when computing its failure rate. [frozen manifests][M] [original failure records][X]

## Follow-up outcomes

The existing worker executed 16 jobs in two preregistered-by-manifest eight-seed panels. In the protection study the primary contrast was −0.0694 first-task MSE vs random locking. In the routing study the primary shifted-context contrast was −3.87 accuracy points vs dense replay despite a +6.45-point clean advantage. Both used fresh seeds, fixed budgets and separate evaluation draws. The two Poseidon comparisons used the pinned Tidal weights (SHA-256 begins a053104a) at repository revision b92654e. The worker jobs added 41,600 actual updates after the historical freeze; keep this exposure separate from the original 150,041. [worker replication manifests][F] [paired seed differences][P] [fresh router contrasts][RF] [dispatch experiment code][RC] [AURA episode receipt][U] [CHIMERA episode receipt][V]

The full portfolio coverage table enumerates all 134 inspected repositories, including those with no eligible comparison. The archive ledger lists all records, including failures. [repository coverage][PV] [run ledger][J]

![Mean learning curves for first-task retention and validation loss](https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/resolve/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/learning-curves.png)

## Statistical reading

A seed is the comparison unit. Match it along with task, split, update allocation and implementation. The reported 95% t intervals describe paired seed differences within assay; they assume approximately well-behaved seed differences and are unadjusted for exploratory contrasts. Historical reports retain their original uncertainty methods. Held-out examples drawn from the same generator assess within-family generalisation. No comparable wall-clock or energy budget spans the entire archive. Per-arm effects, retention, corruption, replication and deployment prerequisites are in the discipline reports and mechanism ranking. [paired seed differences][P] [Study II-A][A] [Study II-B][B] [Study II-C][C]

[P]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/paired-effects.json
[AS]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/campaign2_studies.py.txt
[CS]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/campaign2_adaptive_and_originals.py.txt
[J]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/run-ledger.csv
[M]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/manifests.json.gz
[L]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/learning_curves.json.gz
[CK]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/checkpoints.json.gz
[I]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/historical-file-index.json.gz
[D]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/source_tables.json.gz
[AC]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/protocol-accounting.csv
[AD]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/adapter-source.py.txt
[CFG]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/nexus.yaml.txt
[BUD]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/budget-source.json
[Q]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/launch_campaign2_queue.py.txt
[S]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/SONAPSE-SYMBIOSIS-PAPER.txt
[X]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/failures.json.gz
[GS]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/SONAPSE-SPECTRA-primary_summary.json
[Y]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/sonapse-evo-summary.json
[LAB]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/Sonapse-LAB-2026-11-06-integrated-planning-summary.json
[T]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/oneiris-tensors.json
[E]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/Supermix-Aether-results.json
[H]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/Supermix-Tether-summary.json
[U]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/3578beb4e21f43c1-1ddb700c6046.json
[V]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/RECEIPT.json
[F]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/followup-manifests.json
[RF]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/router-effects.json
[RC]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/router_shift.py.txt
[PV]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/portfolio-coverage.csv
[A]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/STUDY_IIA_SONAPSE_MEMORY_REPAIR.json
[B]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/STUDY_IIB_SUPERMIX_SPECIALIST_INTELLIGENCE.json
[C]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/STUDY_IIC_ADAPTIVE_PROTOTYPE_MOE.json
