# Architectural failures and limitations

## Three interrupted longitudinal jobs

All three failed before a scored result. Each manifest requested skip_help_probe=true, yet the recorded exception names a 15-second help subprocess. SPECTRA and SYMBIOSIS scripts inspect selected arguments or directly run a tier, so passing --help can actually start the workload. The installed source now contains a skip branch. The exception establishes a mismatch between requested and executed behavior. The archived error cannot identify the exact worker bytecode. [original failure records][X] [run ledger][J]

| Failed manifest | Executed probe | Corrective experiment and acceptance evidence |
|---|---|---|
| c2_long_SONAPSE-SYMBIOSIS_11_09e1f | run_pilot.py --help | Use the native two-seed pilot, 11 and 29, once. Invoke without the probe. Preserve each connected/disconnected and native-retention row for isolated, teaching and graft controls. Compare outputs to the historical pilot on the same revision. |
| c2_long_SONAPSE-SPECTRA_101_a135f | run_pilot.py --help | Invoke the native pilot with --offline --no-resume. Use the configured seeds 101 and 202, 18 epochs and the 90-second pilot tier. Log effective split and budget. [SPECTRA tier budgets][SPC] Capture fresh per-arm JSONL including scalar baseline, elapsed time and communication budget. |
| c2_long_SONAPSE-SPECTRA_202_ff435 | run_primary.py --help | After the pilot produces new rows, run the native five-seed primary once with --offline --no-resume. The configured panel is 101, 202, 303, 404 and 505, with 30 epochs and a 420-second tier. [SPECTRA tier budgets][SPC] Check completeness of each regime/arm/seed against its frozen manifest. Retain split identity, paired prediction error and compute. |

A prior verification row can have an assigned step count and no outcome. A successful two-seed script is one protocol run, independent only to the extent its actual seeds differ from historical ones. Neither incident establishes model divergence. The follow-ups above are proposals distinct from the executed protection experiment. [run ledger][J] [queue definition][Q]

## Scientific limits

- Global scaling in the interference assay depressed retention. Combining pruning, consolidation, local gain and replay reached 0.7721 against 0.7944 fixed. Its extra replay updates also change the work per outer step. [Study II-A][A] [factorial study code][AS]
- Explicit specialist regularisation underperformed dense replay, while using supplied domain IDs to identify prototypes helped. This separates routing information from the mere existence of experts. [Study II-B][B] [prototype study code][CS]
- SONAPSE-RECURSION's smooth recurrent successes did not transfer to spiking, contact or closed-loop settings. The historical river task also favored reactive behavior in hazards. [RECURSION benchmarks][R]
- Repeated seed labels, repeated evaluation of monitoring cohorts, last-row metric flattening, overwritten filenames and counter defaults constrain inference. An absent endpoint cannot determine convergence or even the direction of change. [factorial study code][AS] [model and optimizer hashes][T] [run ledger][J]

The II-B “diverse” branch adds load-balancing and sharpness terms. Its code comment also names expert-output decorrelation, but the optimized loss contains no such term. Likewise the anti-forgetting arm combines replay, altered regularisation and weight decay. Its regression cannot identify an isolated effect of decorrelation or replay. [factorial study code][AS]

[X]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/failures.json.gz
[J]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/run-ledger.csv
[SPC]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/c2_long_SONAPSE-SPECTRA_101-experiment_manifest.json
[Q]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/launch_campaign2_queue.py.txt
[A]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/STUDY_IIA_SONAPSE_MEMORY_REPAIR.json
[AS]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/campaign2_studies.py.txt
[B]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/STUDY_IIB_SUPERMIX_SPECIALIST_INTELLIGENCE.json
[CS]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/campaign2_adaptive_and_originals.py.txt
[R]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/sources/SONAPSE-RECURSION-BENCHMARKS.txt
[T]: https://huggingface.co/datasets/Kai9987kai/NEXUS-CROSSRESEARCH/blob/9c3986f19d60aa9257da66e358e4562eb895988d/campaign_ii/interpretation/oneiris-tensors.json
