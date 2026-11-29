# Best-supported mechanisms (revised after Campaign III)

Ranked by measured benefit on fresh panels, replication, robustness to realistic conditions, cost and compatibility. Execution counts and implementation counts play no role. Campaign III evidence is in `CAMPAIGN_III_SCIENTIFIC_RESULTS.md`; earlier evidence is in the Campaign II reports.

| Rank | Mechanism | Evidence | Limits | Decision |
|---|---|---|---|---|
| 1 | **Tether specialist reliability** (Supermix-Tether) | Historical 8 seeds: +17.0 points vs IIT under double damage. Campaign III, new split, 8 new seeds: +23.0 (soft double failure), +14.0 (native double failure). No clean cost. | Fails with IIT under total common-mode failure. Not FLOP-matched. Synthetic posterior corruption on sklearn digits. | **Promote.** Next: real correlated failures (shared-training-data experts) and a compute-matched IIT. |
| 2 | **Importance estimate for memory protection** (SONAPSE substrate) | Campaign II: −0.069 first-task MSE vs random lock (8 seeds). Campaign III: −0.037 old-task MSE vs random across 4 task families × 8 tasks (8 seeds). | The hard mask is beaten on retention by a soft anchor using the same importance, which in turn learns new tasks worse. Synthetic cue recall only. | **Promote the importance signal; treat hard vs soft as a tunable trade-off.** Next: the retention/plasticity frontier on a real continual-learning dataset, with replay as a baseline. |
| 3 | **ONEIRIS recurrent world-model continuation** | 8 seeds: bit-exact native resume; held-out frame, position, drift and long-horizon error all fall steadily from 180 to 600 updates. | Closed-loop planning utility untested. Single compact configuration. | **Extend.** Next: 1,200–2,400-update continuation with a plateau test and a closed-loop control endpoint. |
| 4 | **Task-matched recurrent prediction** (RECURSION) | Historical 32-seed rollout RMSE 0.0022 vs 0.0171. | Regressions on spiking and closed-loop control. Not re-tested in Campaign III. | Keep; gate by dynamics class. Untested this campaign. |
| 5 | **Temporary teaching / distillation after disconnection** (SYMBIOSIS) | Repaired native pilot: transfer 0.52, distillation 0.53, graft 0.48 disconnected, vs live communication collapsing to 0.23. | Two seeds only; the primary panel is not yet rerun. Distillation matches transfer. | Preliminary. Run the native 5-seed primary. |

## Demoted or rejected

| Mechanism | Evidence | Decision |
|---|---|---|
| Context-prototype hard routing | +6 points *only* with privileged domain markers. Reverses under marker rotation (Campaign II: −3.87). Learned and unsupervised routing never discover domains (NMI ≈ 0.01–0.10) and trail dense replay by about 3 points on unseen generators (12 seeds). | **Reject** for deployment; retain as a diagnostic upper bound. |
| Poseidon AURA / CHIMERA controllers | 0 survival gain in 128 paired worlds over 4 scarcity levels. Return lower by 0.37–0.69 everywhere. CHIMERA has 2× inference cost. Consistent with both archived suites. | **Reject.** |
| GenesisEngine reward-modulated plasticity | No held-out foraging difference vs genetic-only or shuffled reward (8 worlds). | **Not supported** at this horizon. Revisit only with multi-generation runs. |
| SPECTRA phase-spectral / connectome claims under offline replication | 7 of 10 tests reproduce exactly; connectome and PDB tests depend on external data that offline mode replaces. | Archived results stand for the reproducible 7. H2, H3 and H7a need online data to re-verify. |
