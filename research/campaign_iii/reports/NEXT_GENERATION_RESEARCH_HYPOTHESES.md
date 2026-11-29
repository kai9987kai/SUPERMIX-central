# Next-generation research hypotheses (after Campaign III)

## Status of the Campaign II proposals

| Proposal | Outcome |
|---|---|
| True expert specialisation without markers | Done (12 seeds). Rejected: no router discovers domains; dense replay wins on unseen generators. |
| Independent ONEIRIS continuation | Done (8 seeds). Validated: bit-exact resume, distinct seeds, held-out improvement through 600 updates. |
| Poseidon AURA / CHIMERA under stress | Done (128 paired worlds). Rejected: no survival gain, lower return. |
| Tether under correlated failure | Done (8 seeds, new split). Validated: +23 points under soft double failure, no clean cost. |
| GenesisEngine adaptation across worlds | Done (8 worlds). No effect detected; horizon too short for evolution. |
| Repair SPECTRA / SYMBIOSIS | Done. Protocols complete; 7/10 SPECTRA tests reproduce exactly offline. |
| Protection across task families | Done (8 seeds × 4 families). Validated vs random; contradicted by soft anchoring on retention. |

## New hypotheses, each with a frozen comparison

| ID | Hypothesis | Design | Primary endpoint |
|---|---|---|---|
| H-T2 | Tether's advantage survives *real* correlated failures | Experts trained on overlapping corrupted subsets of the same data (naturally correlated errors), vs IIT with compute matched by equal FLOPs; 8 new seeds | accuracy on held-out images where ≥2 experts err, Tether − IIT |
| H-M2 | An importance-weighted soft anchor can be tuned to dominate the hard mask on retention *and* plasticity | λ sweep {1, 2, 4, 8} vs hard mask {3, 6, 9 %}, 8 tasks × 4 families + Split-MNIST, replay baseline, 8 seeds | area under the old/new-task MSE frontier |
| H-O2 | ONEIRIS keeps improving held-out prediction beyond 600 updates, and the improvement transfers to closed-loop control | Continue the Campaign III checkpoints (bit-exact resume) to 1,200 / 2,400 updates; fresh-train control at 2,400; embodied evaluation | held-out frame MSE slope; closed-loop goal-reach rate |
| H-G2 | Reward plasticity helps only once selection has acted | GenesisEngine controlled mode, 10–20 generations, same three arms, 8 worlds | frozen unseen-world food per organism |
| H-S2 | Learned routing needs an explicit domain-discovery objective | Gate with an auxiliary clustering / contrastive loss, no markers, 12 seeds | unseen-generator accuracy vs dense replay |
| H-Y2 | Offline distillation equals temporary teaching after disconnection | SYMBIOSIS native 5-seed primary | disconnected accuracy, C5 − B2 |

Rules unchanged: no promotion from a seed panel used for selection; primary endpoints fixed before the panel runs; negative results preserved.
