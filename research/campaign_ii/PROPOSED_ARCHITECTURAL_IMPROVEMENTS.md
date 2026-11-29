# Proposed architectural improvements

1. **Protect only weights with demonstrated old-task importance.** Select a fixed fraction using training data. Compare importance lock, random lock and unlocked arms with identical pruning. Freeze selection before evaluating a new task. The completed follow-up found a small latest-task cost, so the next stage should jointly report old-task MSE, new-task MSE and four-task mean. Test partial release under recurring concepts. [worker replication manifests][F] [paired seed differences][P]
2. **Give the router a deployable context signal.** Replace training-time domain IDs with learned context assignments and route examples before executing experts. Compare against dense replay under equal examples and elapsed time. The completed rotation test reversed the clean benefit. Next test removal and independently learned context, then measure transfer on unmarked tasks. [fresh router contrasts][RF] Profile executed work and test corruption calibration separately. [prototype study code][CS] [Study II-C][C]
3. **Limit global scaling during interference.** Compare global scaling, local gain and unchanged weights within the same protected backbone. Fix all replay examples and count internal updates. The local arm recovered much of the naive loss but did not convincingly exceed fixed topology. [Study II-A][A] [factorial study code][AS]
4. **Use specialist reliability only where it predicts utility.** Retain the ordinary route on clean inputs and adapt when trusted evidence of damage is present. Match donor count and receiver capacity to IIT; test natural shared failures that lack the training corruption signature. [Tether confirmation][H]
5. **Keep the simple policy and offline distiller as acceptance baselines.** AURA/CHIMERA regressed against the frozen policy in the new bounded suite. SYMBIOSIS offline distillation was competitive with online teaching. Additional modules need a paired improvement large enough to offset their extra compute. [AURA episode receipt][U] [CHIMERA episode receipt][V] [SYMBIOSIS paper][S]

These are changes to test. This phase preserved the platform and published experiments through the existing worker.

[F]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/followup-manifests.json
[P]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/paired-effects.json
[RF]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/router-effects.json
[CS]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/campaign2_adaptive_and_originals.py.txt
[C]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/STUDY_IIC_ADAPTIVE_PROTOTYPE_MOE.json
[A]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/STUDY_IIA_SONAPSE_MEMORY_REPAIR.json
[AS]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/campaign2_studies.py.txt
[H]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/Supermix-Tether-summary.json
[U]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/3578beb4e21f43c1-1ddb700c6046.json
[V]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/RECEIPT.json
[S]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/SONAPSE-SYMBIOSIS-PAPER.txt
