# NEXUS Research Context Package (`all_omnis-prime`)
Generated: `2026-11-28T22:39:32.829193+00:00` | Target: `omnis-prime`

## Executive Summary
- Projects: 266 | Experiments: 1694 (Failed: 53) | Failure Diagnostics: 40 | Mechanisms: 18

## Key Mechanisms
- **Dual-Soma / Multi-Compartment Dendrites** (`mech_dual_soma_dendrite`, confidence=`preliminary`): Multi-compartment soma/dendrite integration for local temporal buffering.
- **Neuromodulatory Gating** (`mech_neuromodulation`, confidence=`preliminary`): Global/regional modulatory signals (dopamine/serotonin/ACh analogues) regulating plasticity.
- **Connectome Exchange (SCX)** (`mech_connectome_scx`, confidence=`preliminary`): Portable connectome serialisation and structural lineage exchange.
- **Developmental Morphogenesis** (`mech_morphogenesis`, confidence=`preliminary`): Self-organising developmental growth rules for neural topology.
- **Failure-Guided / Antipode Learning** (`mech_failure_guided`, confidence=`preliminary`): Using correlated errors, negative results, and adversarial diagnostics to guide updates.
- **Structural Pruning & Neurogenesis** (`mech_structural_pruning`, confidence=`preliminary`): Dynamic synapse/neuron elimination and regrowth during development.
- **Neural & Axonal Grafting** (`mech_axonal_graft`, confidence=`preliminary`): Cross-network or cross-connectome grafting of neural sub-circuits.
- **Computational Imagination & Rollout** (`mech_computational_imagination`, confidence=`preliminary`): Internal generative simulation / dream / oneiric rollout for planning.
- **Causal Tracing & Faultline Diagnostics** (`mech_causal_trace`, confidence=`preliminary`): Intervention-based causal attribution and fault localisation.
- **Homeostatic Synaptic Scaling** (`mech_homeostatic_scaling`, confidence=`preliminary`): Activity-dependent gain/threshold regulation preventing runaway excitation or silence.
- **Multimodal Representation Fusion** (`mech_multimodal_fusion`, confidence=`preliminary`): Cross-modal alignment and fusion across vision/text/sequence specialists.
- **STDP & Hebbian Plasticity** (`mech_stdp_hebbian`, confidence=`preliminary`): Spike-timing-dependent or Hebbian local synaptic weight adaptation.
- **Neural Oscillations & Synchrony** (`mech_neural_oscillation`, confidence=`preliminary`): Rhythmic/spectral phase coupling and population synchronisation.
- **Metabolic / Energy Virtualisation** (`mech_metabolic_constraint`, confidence=`preliminary`): Energy-budgeted neural computation and metabolic homeostasis.
- **Mixture-of-Experts (MoE) Routing** (`mech_moe_routing`, confidence=`preliminary`): Sparse or soft gating across specialist sub-networks.

## Experiment Evidence (with Provenance)
- `long_SONAPSE-ORIGIN_137_f57e7c` [queued / controlled_experiment] arch=`SONAPSE-ORIGIN` seed=`137` metrics={} src=`https://github.com/kai9987kai/SONAPSE-ORIGIN`
- `long_Supermix-Aether_137_ef9e19` [queued / controlled_experiment] arch=`Supermix-Aether` seed=`137` metrics={} src=`https://github.com/kai9987kai/Supermix-Aether`
- `long_Supermix-Tether_103_2ffc16` [queued / controlled_experiment] arch=`Supermix-Tether` seed=`103` metrics={} src=`https://github.com/kai9987kai/Supermix-Tether`
- `long_Supermix-Tether_102_0df06f` [queued / controlled_experiment] arch=`Supermix-Tether` seed=`102` metrics={} src=`https://github.com/kai9987kai/Supermix-Tether`
- `long_NEUROWEAVE-N1_256_b7eb36` [queued / controlled_experiment] arch=`NEUROWEAVE-N1` seed=`256` metrics={} src=`https://github.com/kai9987kai/NEUROWEAVE-N1`
- `long_NEUROWEAVE-N1_137_96a500` [queued / controlled_experiment] arch=`NEUROWEAVE-N1` seed=`137` metrics={} src=`https://github.com/kai9987kai/NEUROWEAVE-N1`
- `long_SONAPSE-ONEIRIS_256_3796e8` [queued / controlled_experiment] arch=`SONAPSE-ONEIRIS` seed=`256` metrics={} src=`https://github.com/kai9987kai/SONAPSE-ONEIRIS`
- `long_SONAPSE-ONEIRIS_137_dbb01e` [queued / controlled_experiment] arch=`SONAPSE-ONEIRIS` seed=`137` metrics={} src=`https://github.com/kai9987kai/SONAPSE-ONEIRIS`
- `long_SONAPSE-CONNECTOME_256_0d6bb9` [queued / controlled_experiment] arch=`SONAPSE-CONNECTOME` seed=`256` metrics={} src=`https://github.com/kai9987kai/SONAPSE-CONNECTOME`
- `long_SONAPSE-CONNECTOME_137_775777` [queued / controlled_experiment] arch=`SONAPSE-CONNECTOME` seed=`137` metrics={} src=`https://github.com/kai9987kai/SONAPSE-CONNECTOME`
- `long_GenesisEngine_512_59f670` [queued / controlled_experiment] arch=`GenesisEngine` seed=`512` metrics={} src=`https://github.com/kai9987kai/GenesisEngine`
- `long_GenesisEngine_256_2c29a4` [queued / controlled_experiment] arch=`GenesisEngine` seed=`256` metrics={} src=`https://github.com/kai9987kai/GenesisEngine`
- `sci3_NEURO-VIRTUAL_42_54cc51` [completed / controlled_experiment] arch=`NEURO-VIRTUAL` seed=`42` metrics={'provenance.nodes': 238.0, 'provenance.directedEdges': 4851.0, 'provenance.summedWeight': 20847.0, 'provenance.rawFiles.bytes': 1120.0} src=`https://github.com/kai9987kai/NEURO-VIRTUAL`
- `sci3_Supermix-Tether_101_dbd475` [completed / controlled_experiment] arch=`Supermix-Tether` seed=`101` metrics={'seed': 101.0, 'completed_rows': 6.0, 'classes': 10.0, 'features': 64.0, 'images': 1797.0, 'schema_version': 1.0, 'split_seed': 1729.0, 'rows': 7.0, 'config.batch_size': 128.0, 'config.data_seed': 1729.0, 'config.donor_steps': 180.0, 'config.effect_weight': 1.0, 'config.eval_size': 512.0, 'config.invariance_weight': 1.0, 'config.learning_rate': 0.02, 'config.steps': 400.0, 'config.threads': 2.0, 'config.validation_every': 50.0, 'rows.donors.config.initialization_seed': 3415720480.0, 'rows.donors.config.input_dim': 64.0, 'rows.donors.config.num_classes': 10.0, 'rows.donors.config.schema_version': 1.0, 'rows.donors.schema_version': 1.0, 'rows.donors.seed': 3415720480.0, 'rows.donors.steps': 180.0, 'rows.metrics.damage_common.accuracy': 0.001953125, 'rows.metrics.damage_common.correct_pair_rate': 0.0, 'rows.metrics.damage_common.damaged_accuracy': 0.001953125, 'rows.metrics.damage_common.donor_erased_accuracy': 0.087890625, 'rows.metrics.damage_common.donor_erasure_gap': -0.0859375, 'rows.metrics.damage_common.effect_error': 2.0, 'rows.metrics.damage_common.invariance_error': 5.0900731609228056e-09, 'rows.metrics.damage_common.irrelevant_accuracy': 0.001953125, 'rows.metrics.damage_common.irrelevant_consistency': 1.0, 'rows.metrics.damage_common.relevant_accuracy': 0.08984375, 'rows.metrics.damage_common.selected_shuffle_accuracy': 0.083984375, 'rows.metrics.damage_one.accuracy': 0.9765625, 'rows.metrics.damage_one.correct_pair_rate': 0.95703125, 'rows.metrics.damage_one.damaged_accuracy': 0.9765625, 'rows.metrics.damage_one.donor_erased_accuracy': 0.087890625, 'rows.metrics.damage_one.donor_erasure_gap': 0.888671875, 'rows.metrics.damage_one.effect_error': 0.0776502908318073, 'rows.metrics.damage_one.invariance_error': 3.355624214504644e-08, 'rows.metrics.damage_one.irrelevant_accuracy': 0.9765625, 'rows.metrics.damage_one.irrelevant_consistency': 1.0, 'rows.metrics.damage_one.relevant_accuracy': 0.978515625, 'rows.metrics.damage_one.selected_shuffle_accuracy': 0.107421875, 'rows.metrics.damage_two.accuracy': 0.970703125, 'rows.metrics.damage_two.correct_pair_rate': 0.953125, 'rows.metrics.damage_two.damaged_accuracy': 0.970703125, 'rows.metrics.damage_two.donor_erased_accuracy': 0.087890625, 'rows.metrics.damage_two.donor_erasure_gap': 0.8828125, 'rows.metrics.damage_two.effect_error': 0.08057238267261453, 'rows.metrics.damage_two.invariance_error': 4.1542672382121733e-08, 'rows.metrics.damage_two.irrelevant_accuracy': 0.970703125, 'rows.metrics.damage_two.irrelevant_consistency': 1.0, 'rows.metrics.damage_two.relevant_accuracy': 0.98046875, 'rows.metrics.damage_two.selected_shuffle_accuracy': 0.107421875, 'rows.metrics.heldout_independent.accuracy': 0.974609375, 'rows.metrics.heldout_independent.correct_pair_rate': 0.95703125, 'rows.metrics.heldout_independent.damaged_accuracy': 0.9765625, 'rows.metrics.heldout_independent.donor_erased_accuracy': 0.087890625, 'rows.metrics.heldout_independent.donor_erasure_gap': 0.88671875, 'rows.metrics.heldout_independent.effect_error': 0.07637590101952683, 'rows.metrics.heldout_independent.invariance_error': 3.471625708151279e-08, 'rows.metrics.heldout_independent.irrelevant_accuracy': 0.974609375, 'rows.metrics.heldout_independent.irrelevant_consistency': 1.0, 'rows.metrics.heldout_independent.relevant_accuracy': 0.98046875, 'rows.metrics.heldout_independent.selected_shuffle_accuracy': 0.107421875, 'rows.seed': 101.0, 'comparisons.mean_difference': -0.001953125, 'provenance.dataset_manifest.classes': 10.0, 'provenance.dataset_manifest.features': 64.0, 'provenance.dataset_manifest.images': 1797.0, 'provenance.dataset_manifest.schema_version': 1.0, 'provenance.dataset_manifest.split_seed': 1729.0} src=`https://github.com/kai9987kai/Supermix-Tether`
- `sci3_SONAPSE-MORPHOGENESIS_42_24e4d2` [failed / negative_result] arch=`SONAPSE-MORPHOGENESIS` seed=`42` metrics={} src=`https://github.com/kai9987kai/SONAPSE-MORPHOGENESIS`
- `sci2_Supermix-Aether_42_7fd2e2` [completed / controlled_experiment] arch=`Supermix-Aether` seed=`42` metrics={'metadata.environment.torch_threads': 1.0, 'runs.seed': 47.0, 'runs.parameter_count': 28660.0, 'runs.train_seconds': 5.560429999983171, 'runs.executed_support_steps': 1600.0, 'runs.resources.parameter_count': 28660.0, 'runs.resources.parameter_bytes': 114640.0, 'runs.resources.persistent_buffer_bytes': 109136.0, 'runs.resources.step_flops': 3876871.0, 'runs.resources.payload_bytes_per_tick': 12288.0, 'runs.resources.phase_pilot_fraction': 0.25, 'runs.transport_conformance.payload_bytes_per_tick': 12288.0, 'runs.transport_conformance.max_absolute_error': 3.421628537447763e-08, 'runs.training_updates': 40.0, 'runs.training_curve.update': 40.0, 'runs.training_curve.loss': 1.823237419128418, 'runs.training_curve.gradient_norm': 0.6021036505699158, 'runs.training_curve.support_action_accuracy': 0.125, 'runs.evaluation.success_rate': 0.25, 'runs.evaluation.mean_return': 0.17250000000000001, 'runs.evaluation.executed_steps': 192.0, 'runs.evaluation.episodes.seed': 1000047023.0, 'runs.evaluation.episodes.return': -0.09, 'runs.retention.success_rate': 0.2916666666666667, 'runs.retention.mean_return': 0.19625, 'runs.retention.executed_steps': 236.0, 'runs.retention.episodes.seed': 2000047023.0, 'runs.retention.episodes.return': -0.11, 'runs.interventions.zero_gain.success_rate': 0.25, 'runs.interventions.zero_gain.mean_return': 0.17250000000000001, 'runs.interventions.zero_gain.executed_steps': 192.0, 'runs.interventions.zero_gain.episodes.seed': 1000047023.0, 'runs.interventions.zero_gain.episodes.return': -0.09, 'runs.interventions.erase_packets.success_rate': 0.25, 'runs.interventions.erase_packets.mean_return': 0.17250000000000001, 'runs.interventions.erase_packets.executed_steps': 192.0, 'runs.interventions.erase_packets.episodes.seed': 1000047023.0, 'runs.interventions.erase_packets.episodes.return': -0.09, 'runs.interventions.shuffle_phase.success_rate': 0.25, 'runs.interventions.shuffle_phase.mean_return': 0.17250000000000001, 'runs.interventions.shuffle_phase.executed_steps': 192.0, 'runs.interventions.shuffle_phase.episodes.seed': 1000047023.0, 'runs.interventions.shuffle_phase.episodes.return': -0.09, 'runs.interventions.random_phase.success_rate': 0.25, 'runs.interventions.random_phase.mean_return': 0.17250000000000001, 'runs.interventions.random_phase.executed_steps': 192.0, 'runs.interventions.random_phase.episodes.seed': 1000047023.0, 'runs.interventions.random_phase.episodes.return': -0.09, 'environment.torch_threads': 1.0, 'files.size_bytes': 145667.0, 'schema_version': 1.0, 'config.updates': 40.0, 'config.batch_size': 8.0, 'config.evaluation_episodes': 24.0, 'config.learning_rate': 0.003, 'config.delay': 3.0, 'config.horizon': 9.0, 'config.retention_delay': 5.0, 'config.retention_margin': 0.05, 'config.min_confirmatory_seeds': 30.0, 'updates': 40.0, 'batch_size': 8.0, 'evaluation_episodes': 24.0, 'learning_rate': 0.003, 'delay': 3.0, 'horizon': 9.0, 'retention_delay': 5.0, 'retention_margin': 0.05, 'min_confirmatory_seeds': 30.0} src=`https://github.com/kai9987kai/Supermix-Aether`
- `sci2_SONAPSE-MORPHOGENESIS_7_26e5ae` [failed / negative_result] arch=`SONAPSE-MORPHOGENESIS` seed=`7` metrics={} src=`https://github.com/kai9987kai/SONAPSE-MORPHOGENESIS`
- `sci2_Supermix-Tether_42_da719c` [failed / negative_result] arch=`Supermix-Tether` seed=`42` metrics={} src=`https://github.com/kai9987kai/Supermix-Tether`
- `sci2_NEURO-VIRTUAL_42_f5458d` [failed / negative_result] arch=`NEURO-VIRTUAL` seed=`42` metrics={'provenance.nodes': 238.0, 'provenance.directedEdges': 4851.0, 'provenance.summedWeight': 20847.0, 'provenance.rawFiles.bytes': 1120.0} src=`https://github.com/kai9987kai/NEURO-VIRTUAL`
- `ablate_sonapse_full_sonapse_dual_soma_homeostatic_2026` [completed / controlled_experiment] arch=`full_sonapse_dual_soma_homeostatic` seed=`2026` metrics={'phase1_retention_score': 0.993996, 'heldout_noisy_prediction_error': 0.006691, 'connection_density': 0.829365} src=`https://github.com/kai9987kai/SONAPSE-central`

## Failures & Negative Results
- `execution_failure` in `orig_SONAPSE-CONNECTOME_42_cfc04b`: Exit code 1: eback (most recent call last):
  File "C:\Users\kai99\Desktop\kjk\data\workspaces\orig_SONAPSE-CONNECTOME_42_cfc04b\repo\sonapse_connectome\experiments\benchmark.py", line 9, in <module>
    from ..brain.atlas import AnatomicalAtlas
ImportError: attempted relative import with no known parent package
- `execution_failure` in `orig_SONAPSE-ONEIRIS_42_1aeaa2`: Exit code 1: Traceback (most recent call last):
  File "C:\Users\kai99\Desktop\kjk\data\workspaces\orig_SONAPSE-ONEIRIS_42_1aeaa2\repo\sonapse_oneiris\train.py", line 4, in <module>
    from .world import Arena, ACTIONS, frame
ImportError: attempted relative import with no known parent package
- `execution_failure` in `orig_SONAPSE-ORIGIN_42_e9f920`: Exit code 1: Traceback (most recent call last):
  File "C:\Users\kai99\Desktop\kjk\data\workspaces\orig_SONAPSE-ORIGIN_42_e9f920\repo\sonapse_origin\cli.py", line 8, in <module>
    from .experiments import (
ImportError: attempted relative import with no known parent package
- `execution_failure` in `orig_SONAPSE-SCX_42_983e24`: Exit code 1: Traceback (most recent call last):
  File "C:\Users\kai99\Desktop\kjk\data\workspaces\orig_SONAPSE-SCX_42_983e24\repo\src\sonapse_scx\cli.py", line 16, in <module>
    from . import __version__
ImportError: attempted relative import with no known parent package
- `runtime_exception` in `orig_Supermix_42_ca7ba2`: Command '['git', 'clone', '--depth', '1', '--single-branch', 'https://github.com/kai9987kai/Supermix', 'C:\\Users\\kai99\\Desktop\\kjk\\data\\workspaces\\orig_Supermix_42_ca7ba2\\repo']' timed out after 90 seconds
- `execution_failure` in `orig_SUPERMIX-ANTIPODE_42_c98ebe`: Exit code 1: Usage: python scripts/commit_review_batches.py <authored_json_path>
- `execution_failure` in `orig_supermix-archimedes_42_89b824`: Git clone failed: Cloning into 'C:\Users\kai99\Desktop\kjk\data\workspaces\orig_supermix-archimedes_42_89b824\repo'...
Filtering content: 100% (1/1)
Downloading models/supermix-v93/data/malecns_hemispheres_384.npz (721
- `execution_failure` in `orig_Supermix-expanse_42_47cb52`: Exit code 1: ^^
  File "C:\Users\kai99\AppData\Local\Programs\Python\Python312\Lib\site-packages\torch\serialization.py", line 776, in __init__
    super().__init__(open(name, mode))  # noqa: SIM115
                     ^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'champion_model.pth'
- `execution_failure` in `orig_Supermix-Expanse-v2_42_6b4f60`: Exit code 1: ^^
  File "C:\Users\kai99\AppData\Local\Programs\Python\Python312\Lib\site-packages\torch\serialization.py", line 776, in __init__
    super().__init__(open(name, mode))  # noqa: SIM115
                     ^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'champion_model.pth'
- `execution_failure` in `orig_Supermix-Tether_42_dec69e`: Exit code 1: Traceback (most recent call last):
  File "C:\Users\kai99\Desktop\kjk\data\workspaces\orig_Supermix-Tether_42_dec69e\repo\tether\experiment.py", line 22, in <module>
    from . import __version__
ImportError: attempted relative import with no known parent package
- `execution_failure` in `orig_GenesisEngine_42_02bc64`: Exit code 1: Traceback (most recent call last):
  File "C:\Users\kai99\Desktop\kjk\data\workspaces\orig_GenesisEngine_42_02bc64\repo\src\genesis\cli.py", line 8, in <module>
    from . import __version__
ImportError: attempted relative import with no known parent package
- `execution_failure` in `orig_morpheus_42_c99315`: Exit code 1: Traceback (most recent call last):
  File "C:\Users\kai99\Desktop\kjk\data\workspaces\orig_morpheus_42_c99315\repo\src\morpheus\train.py", line 24, in <module>
    from . import anatomy
ImportError: attempted relative import with no known parent package
- `execution_failure` in `orig_NEURO-VIRTUAL_42_5f988f`: Exit code 1: Traceback (most recent call last):
  File "C:\Users\kai99\Desktop\kjk\data\workspaces\orig_NEURO-VIRTUAL_42_5f988f\repo\src\neuro_virtual\cli.py", line 10, in <module>
    from .runner import run_experiment_stage
ImportError: attempted relative import with no known parent package
- `execution_failure` in `orig_NEUROWEAVE-N1_42_b3e073`: Exit code 2: usage: cli.py [-h] {smoke,pilot,primary,dashboard} ...
cli.py: error: the following arguments are required: cmd
- `execution_failure` in `orig_NexusBioTwin_42_1fc56f`: Exit code 1: Traceback (most recent call last):
  File "C:\Users\kai99\Desktop\kjk\data\workspaces\orig_NexusBioTwin_42_1fc56f\repo\src\nexusbiotwin\cli.py", line 6, in <module>
    from .compiler import compile_mission, load_mission, write_run
ImportError: attempted relative import with no known parent package

## Active Hypotheses
- `hyp_cross_homeostatic_moe_8faa65`: Applying SONAPSE-style homeostatic activity regulation to SUPERMIX specialist routers may reduce catastrophic forgetting and routing collapse without increasing active parameter count. (supporting=['exp_sonapse_137_0a52e779', 'exp_sonapse_42_6d88c165', 'exp_supermix_137_5978fd47', 'exp_supermix_42_45d66244'])
- `hyp_cross_homeostatic_moe_79353e`: Applying SONAPSE-style homeostatic activity regulation to SUPERMIX specialist routers may reduce catastrophic forgetting and routing collapse without increasing active parameter count. (supporting=['orig_NexusBioTwin_42_1fc56f', 'orig_NEUROWEAVE-N1_42_b3e073', 'orig_NEURO-VIRTUAL_42_5f988f', 'orig_OmniForge_42_479b09', 'orig_Omega-Chat_42_e6417a'])
- `hyp_sonapse_dual_soma_homeostasis`: Enabling dual-soma dendritic state integration alongside periodic synaptic pruning and homeostatic firing-rate scaling maintains connectome stability while improving associative recall. (supporting=['exp_sonapse_2026_8ab6fce5', 'exp_sonapse_137_1d90295f', 'exp_sonapse_42_44b8f0cd', 'html_NeuroPulse-CableLab_42', 'orig_SONAPSE-RECURSION_42_12732c'])
- `hyp_supermix_router_entropy`: Maintaining normalised expert utilisation entropy above 0.7 prevents specialist routing collapse and reduces validation loss variance across seeds. (supporting=['exp_supermix_2026_f88cf293', 'exp_supermix_137_476bad83', 'exp_supermix_42_3a36b9e0', 'orig_NexusSearch_42_a1bfa5', 'orig_Supermix-Poseidon_42_295b21'])
- `hyp_cross_homeostatic_moe_a87e31`: Applying SONAPSE-style homeostatic activity regulation to SUPERMIX specialist routers may reduce catastrophic forgetting and routing collapse without increasing active parameter count. (supporting=['exp_sonapse_2026_8ab6fce5', 'exp_sonapse_137_1d90295f', 'exp_sonapse_42_44b8f0cd', 'exp_supermix_2026_f88cf293', 'exp_supermix_137_476bad83'])

## OMNIS-PRIME Cross-Programme Synthesis
{
  "validated_sonapse_mechanisms": [
    "Dual-Soma / Multi-Compartment Dendrites",
    "Neuromodulatory Gating",
    "Connectome Exchange (SCX)",
    "Developmental Morphogenesis",
    "Structural Pruning & Neurogenesis",
    "Neural & Axonal Grafting",
    "Computational Imagination & Rollout",
    "Homeostatic Synaptic Scaling",
    "STDP & Hebbian Plasticity",
    "Neural Oscillations & Synchrony",
    "Metabolic / Energy Virtualisation"
  ],
  "validated_supermix_mechanisms": [
    "Failure-Guided / Antipode Learning",
    "Multimodal Representation Fusion",
    "Mixture-of-Experts (MoE) Routing",
    "Knowledge Distillation & Grafting"
  ],
  "shared_mechanisms": [
    "Causal Tracing & Faultline Diagnostics",
    "Continual Learning & Experience Replay",
    "Neuroevolution & Genetic Search"
  ],
  "future_evidence_banks": [
    "GENESIS-EVIDENCE",
    "MNEMOS-EVIDENCE",
    "AEGIS-EVIDENCE",
    "BIOS-EVIDENCE",
    "SIGNAL-EVIDENCE",
    "MECHANICA-EVIDENCE"
  ],
  "caution": "Do not combine mechanisms without controlled additive/antagonistic ablation experiments."
}