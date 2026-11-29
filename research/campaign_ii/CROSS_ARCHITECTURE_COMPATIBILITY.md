# Cross-architecture compatibility

| Candidate transfer | Required interface and intervention | Evidence boundary and failure test |
|---|---|---|
| Protected synapses → expert weights | A stable coordinate system, importance measured on training examples, explicit budget for locked parameters. Pair importance against random protection within the same expert and routing policy. | Protection worked on associative matrices; a routed model may instead need to relearn recurring tasks. Score both old- and new-domain errors. [worker replication manifests][F] [paired seed differences][P] |
| Prototype router → Aether or Poseidon | Provide only context observable before the decision. Include blind, learned-context and supervised-context routes plus dense/ordinary policy controls. Match forward calls as well as update counts. | A controlled rotation reversed the clean routing advantage on eight fresh seeds. [fresh router contrasts][RF] Historical domain IDs are unusually informative. Offline classification evidence does not establish closed-loop reward. [prototype study code][CS] [Aether pilot][E] [AURA episode receipt][U] [CHIMERA episode receipt][V] |
| Teacher transfer → multi-host graft | Require matching input/target semantics, disconnection test and exact rollback. Compare connected versus disconnected, offline logits versus online teacher, and donor slots versus random slots. | Disconnected skill can persist; a simpler distiller was competitive. One NEUROGRAFT result depended on a single seed. [SYMBIOSIS paper][S] [NEUROGRAFT paired report][Z] |
| Tether reliability → routed ensemble | Requires multiple calibrated posterior distributions. Include natural, single-expert and correlated/common-mode damage. | Historic two-donor damage advantage can depend on the signature of fabricated posteriors. Validate clean held-out accuracy and gate against the IIT baseline. [Tether confirmation][H] |
| Learned dynamics → policy planning | Require state/action calibration, rollout-horizon control and fallback policy. Match model evaluations. | Smooth trajectory gains coexist with worse feedback-loop error and hazard survival. [RECURSION benchmarks][R] |

No cross-architecture combination in this table has a demonstrated joint benefit in Campaign II. A four-arm design (neither, each alone, both) identifies an interaction by subtracting the two marginal effects from the combined change, with paired seeds and independent evaluation worlds. Transfer should proceed only on a named target outcome and an explicit cost budget.

[F]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/followup-manifests.json
[P]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/paired-effects.json
[RF]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/router-effects.json
[CS]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/campaign2_adaptive_and_originals.py.txt
[E]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/Supermix-Aether-results.json
[U]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/3578beb4e21f43c1-1ddb700c6046.json
[V]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/RECEIPT.json
[S]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/SONAPSE-SYMBIOSIS-PAPER.txt
[Z]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/NEUROGRAFT-final-report.json
[H]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/Supermix-Tether-summary.json
[R]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/SONAPSE-RECURSION-BENCHMARKS.txt
