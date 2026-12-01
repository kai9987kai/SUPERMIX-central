# Independent replication report (Campaign IV, 2026-12-01)

Scope: the 28 repositories that had a single genuine Campaign III run. 16 were given a new seed panel at the same pinned commit. Seed-list-only variant files are hashed in each receipt.

- Receipts: `replication/c4_rep_*.json`.
- Independence check: output hashes compared with the Campaign III receipt; value-level for files with timestamps.

## Status

| State | Count | Repositories |
|---|---|---|
| Independent replication completed and analysed | 4 | QuantumBot, CORTEX-ECCNR, Two-Soma-Neuron-Lab, didactic-lamp |
| Independent replication completed, outputs verified new, outcome analysis pending | 9 | NEURO-VIRTUAL, NEUROWEAVE-N1 (seed-dependent files only), CROSSWIRE, Mnemorph, Evolution-Paradox, SONAPSE-MORPHOGENESIS, SUPERMIX-ANTIPODE, TESSERA, SONAPSE-ORIGIN (sample size 30) |
| Completed, independence not verifiable from receipts | 1 | NEUROWEAVE-LAB (browser lab; Campaign III receipt has no file hashes) |
| **Exact deterministic reproduction, not independent** | 1 | morpheus. H1 uses a fixed set of 128 tissues, `--seeds` does not reach it, and the result is identical to Campaign III to every digit. Needs a protocol that varies tissue generation. |
| Failed twice, re-queued (third attempt) | 1 | NEUROGRAFT. Its CLI refuses an existing output directory, and the wrapper pre-created one. |
| No protocol yet | 12 | FIELDLEDGER, Envo-agent-os, CIFAR-100, Supermix-expanse, supermix-archimedes, CausalTrace-Lab, Causeway, HYPERION-20, SONAPSE-FRACTAL, SONAPSE-SCX, sonapse-evo, SONAPSE-RECURSION |

## Analysed outcomes

| Repository | Campaign III claim | Independent panel | Verdict |
|---|---|---|---|
| QuantumBot | quantum ≈ linear (93.9 vs 92.0) | New seeds 5–11, quantum − linear: +1.75 [−10.1, +12.4], 4/7. Vs MLP +28.2 [10.0, 47.5]; vs random +84.4. | **Replicated null** vs linear. |
| CORTEX-ECCNR | 0 task success; fixed connectome ≥ plasticity | 5 new replicates: success ≤ 0.008 in all 10 conditions. Rewired control −1.80 vs fixed −2.21 reward (CIs overlap). | **Replicated null.** |
| Two-Soma-Neuron-Lab | no held-out/stress difference vs point neurons | 20 new seeds. Held-out: dual −2.1 [−3.9, −0.3], open −2.8 [−5.2, −0.4], DSAG −3.2 [−5.3, −1.2] points vs point neuron. OOD: no difference. | **Stronger negative:** the biological soma variants are slightly worse held-out. |
| didactic-lamp | resource-recovery intervention | 10 new seeds: persistence +66 ticks (7/10). Final population and species +0.2 (2/10, no effect). | Persistence effect replicates in direction; population effect absent. |
| morpheus H1 | self-model null (p = 0.29) | Identical output (not independent). | Reproduced exactly; independence **pending**. |

Native seed propagation was verified by output differences in every case except morpheus. In NEUROWEAVE-N1, 13 of 15 output files are seed-independent KiCad netlists and BOMs; the two scientific outputs changed.
