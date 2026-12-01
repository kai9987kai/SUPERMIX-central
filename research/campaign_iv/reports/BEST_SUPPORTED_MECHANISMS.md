# Best-supported mechanisms (revised after Campaign IV, 2026-12-01)

Ranks follow measured, replicated, held-out benefit at matched cost. Earlier promise counts for nothing. Campaign IV evidence: `CAMPAIGN_IV_SCIENTIFIC_RESULTS.md`, `SUPERMIX_V93_ATTRIBUTION.json`, `CAMPAIGN_IV_RESULTS.json`.

| Rank | Mechanism | Campaign IV evidence | Limits | Decision |
|---|---|---|---|---|
| 1 | **Tether specialist reliability** | Third independent panel: 8 seeds, new partition 3141. Worst recoverable condition +11.9 points vs IIT [7.6, 16.5], 8/8, p = 0.008. A 3-Tether ensemble beats a 3-IIT ensemble by +14.3. Two-expert-failure recovery 0.997 vs 0.861. | **Common-mode failure (all experts agree on the same wrong class) is unrecoverable for every system (~0.2 %).** Calibration unchanged (ECE ≈ 0.20). Synthetic digits. | **Promote (replicated ×3).** The common-mode failure problem is the top open problem. |
| 2 | **Experience replay for continual learning** | Synthetic frontier (10 seeds × 4 families): replay forms the Pareto front. Real UCI digits (10 seeds): split 0.185 → 0.544, permuted 0.561 → 0.744, 10/10 each. | Small MLP / small dataset; buffer of 20 per class. | **Promote over importance-based protection.** |
| 3 | **Training-data coverage of task families** (SUPERMIX v93) | The +18-point v89 → v93 gain lies entirely on 11 families newly added to v93's corpus. Replicated on panel 5151: new families 5.5 % → 74.5 %; old families 93.5 → 91.6 % (n.s.). Removing all CNS gates changes ≤ 1/210 replies on both panels. | Expert births and the appended layer are not ablated. A retrained v89-architecture-on-v93-data control is outstanding. The benchmark families come from the training generators, so this is not an unseen-generator test. | **Attribute v93's gain to data coverage, provisionally.** The CNS hemispheres are inert at inference. Neurogenesis is unresolved, not refuted. |
| 4 | **Continuing genuine trained states** (ONEIRIS) | 5 seeds, native resume to 2400. One-step error falls at every stage, and continuation beats fresh training at matched marginal budget (−0.00034, 5/5). | Frame MSE plateaus after 1200; long-horizon drift does not improve. n = 5 (p floor 0.0625). | **Keep; stop at about 1200 updates** for frame accuracy. |
| 5 | **Hard importance mask** (SONAPSE) | Best old-task retention on split digits (0.629) but plasticity 0.70. On the synthetic frontier, only low lock rates are near-optimal. | Dominated by replay on mean accuracy. | **Demote to a niche retention-at-all-costs option.** |
| 6 | **Prioritized replay** (NEUROGRAFT) | Campaign III: about 4× sample efficiency. Campaign IV 8-seed replication is queued. | — | Keep pending replication. |
| 7 | **Distributed memory traces** (MOLT) | Unchanged from Campaign III. | Single lab. | Hypothesis. |
| 8 | **Distillation after disconnection** (SYMBIOSIS) | Unchanged. | 2 seeds. | Preliminary. |

## Demoted or rejected in Campaign IV

| Mechanism | Evidence | Decision |
|---|---|---|
| FAULTLINE joint worst-condition selection *on top of Tether* | It picks Tether members; −0.05 points vs a plain 3-Tether ensemble [−0.2, +0.1]. Joint and accuracy policies are identical. | **No added value** when Tether is available. Its Campaign III result stands only for non-Tether pools. |
| Conventional ensembling under correlated failure | 3-IIT vs 1-IIT: −2.4 points on the worst recoverable condition [−6.1, +0.5]. | **Not protective.** |
| Soft importance-weighted anchoring (EWC-style) | Dominated at every λ on the synthetic frontier. On real digits, λ ≤ 10 is ≈ no effect on split data and +0.06 on permuted. λ ≥ 100 diverges at this step size. | **Demote below replay and hard masking.** |
| Supermix v93 CNS hemispheres (fly connectome core) | All four CNS gates zeroed: 209/210 identical replies on two panels. | **Inert at inference.** Consistent with the Campaign III connectome negatives. |

All Campaign III rejections not listed here stand unchanged: AURA/CHIMERA, marker-free routing, connectome wiring, ANTIPODE, SYNAPSE-X, CORTEX plasticity, FLY-DIAMOND upgrade, ODDITY, Two-Soma, Graft-brain, QuantumBot, morpheus, Evolution-Paradox, OMNIS complexity, LATTICE planner and pulse codes, Archimedes fly core.

## Open problems, in priority order

1. **Common-mode specialist failure.** No tested system recovers when all experts agree on the same fabricated answer. A detection signal (cross-modal consistency, input-level anomaly) is needed rather than another aggregator.
2. **v93 isolation.** Retrain v89's architecture on the v93 mix (about 19.5 h), and ablate born experts and the grown layer.
3. **Evaluation on unseen generators** for SUPERMIX.
