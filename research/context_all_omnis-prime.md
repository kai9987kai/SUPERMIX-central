# NEXUS Research Context Package (`all_omnis-prime`)
Generated: `2026-11-29T10:32:43.254769+00:00` | Target: `omnis-prime`

## Executive Summary
- Projects: 266 | Experiments: 1851 (Failed: 58) | Failure Diagnostics: 45 | Mechanisms: 18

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
- `c2_ver_Sonapse-LAB_42_973fd` [completed / controlled_experiment] arch=`Sonapse-LAB` seed=`42` metrics={} src=`https://github.com/kai9987kai/Sonapse-LAB`
- `c2_ver_SONAPSE-SPECTRA_101_fcd44` [completed / controlled_experiment] arch=`SONAPSE-SPECTRA` seed=`101` metrics={} src=`https://github.com/kai9987kai/SONAPSE-SPECTRA`
- `c2_ver_SONAPSE-SYMBIOSIS_42_aec26` [completed / controlled_experiment] arch=`SONAPSE-SYMBIOSIS` seed=`42` metrics={} src=`https://github.com/kai9987kai/SONAPSE-SYMBIOSIS`
- `c2_orig_Supermix-Poseidon_42_ba2b2` [completed / controlled_experiment] arch=`Supermix-Poseidon` seed=`42` metrics={} src=`https://github.com/kai9987kai/Supermix-Poseidon`
- `c2_orig_Sonapse-LAB_42_051ba` [failed / negative_result] arch=`Sonapse-LAB` seed=`42` metrics={} src=`https://github.com/kai9987kai/Sonapse-LAB`
- `c2_orig_sonapse-evo_42_bc3e7` [failed / negative_result] arch=`sonapse-evo` seed=`42` metrics={} src=`https://github.com/kai9987kai/sonapse-evo`
- `c2_orig_CORTEX-ECCNR_42_ef9dc` [failed / negative_result] arch=`CORTEX-ECCNR` seed=`42` metrics={} src=`https://github.com/kai9987kai/CORTEX-ECCNR`
- `c2_orig_SONAPSE-RECURSION_42_1dd44` [completed / controlled_experiment] arch=`SONAPSE-RECURSION` seed=`42` metrics={} src=`https://github.com/kai9987kai/SONAPSE-RECURSION`
- `c2_orig_SONAPSE-SPECTRA_101_6fde9` [failed / controlled_experiment] arch=`SONAPSE-SPECTRA` seed=`101` metrics={} src=`https://github.com/kai9987kai/SONAPSE-SPECTRA`
- `c2_orig_SONAPSE-SYMBIOSIS_42_df9f2` [failed / controlled_experiment] arch=`SONAPSE-SYMBIOSIS` seed=`42` metrics={} src=`https://github.com/kai9987kai/SONAPSE-SYMBIOSIS`
- `c2_supermix_08_prototype_routed_top1_sparse_moe_replay_4096` [completed / controlled_experiment] arch=`08_prototype_routed_top1_sparse_moe_replay` seed=`4096` metrics={'test_accuracy': 0.403125, 'domain01_retention_accuracy': 0.2625, 'corrupted_test_accuracy': 0.396875, 'expected_calibration_error': 0.488209, 'router_domain_mutual_info_bits': 1.336956} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `c2_supermix_08_prototype_routed_top1_sparse_moe_replay_2026` [completed / controlled_experiment] arch=`08_prototype_routed_top1_sparse_moe_replay` seed=`2026` metrics={'test_accuracy': 0.471875, 'domain01_retention_accuracy': 0.31875, 'corrupted_test_accuracy': 0.390625, 'expected_calibration_error': 0.43147, 'router_domain_mutual_info_bits': 1.332845} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `c2_supermix_08_prototype_routed_top1_sparse_moe_replay_1729` [completed / controlled_experiment] arch=`08_prototype_routed_top1_sparse_moe_replay` seed=`1729` metrics={'test_accuracy': 0.465625, 'domain01_retention_accuracy': 0.3125, 'corrupted_test_accuracy': 0.415625, 'expected_calibration_error': 0.428198, 'router_domain_mutual_info_bits': 1.355486} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `c2_supermix_08_prototype_routed_top1_sparse_moe_replay_1024` [completed / controlled_experiment] arch=`08_prototype_routed_top1_sparse_moe_replay` seed=`1024` metrics={'test_accuracy': 0.490625, 'domain01_retention_accuracy': 0.34375, 'corrupted_test_accuracy': 0.4375, 'expected_calibration_error': 0.401822, 'router_domain_mutual_info_bits': 1.332487} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `c2_supermix_08_prototype_routed_top1_sparse_moe_replay_512` [completed / controlled_experiment] arch=`08_prototype_routed_top1_sparse_moe_replay` seed=`512` metrics={'test_accuracy': 0.5375, 'domain01_retention_accuracy': 0.36875, 'corrupted_test_accuracy': 0.440625, 'expected_calibration_error': 0.364684, 'router_domain_mutual_info_bits': 1.353965} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `c2_supermix_08_prototype_routed_top1_sparse_moe_replay_256` [completed / controlled_experiment] arch=`08_prototype_routed_top1_sparse_moe_replay` seed=`256` metrics={'test_accuracy': 0.48125, 'domain01_retention_accuracy': 0.325, 'corrupted_test_accuracy': 0.43125, 'expected_calibration_error': 0.414631, 'router_domain_mutual_info_bits': 1.347285} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `c2_supermix_08_prototype_routed_top1_sparse_moe_replay_137` [completed / controlled_experiment] arch=`08_prototype_routed_top1_sparse_moe_replay` seed=`137` metrics={'test_accuracy': 0.490625, 'domain01_retention_accuracy': 0.33125, 'corrupted_test_accuracy': 0.396875, 'expected_calibration_error': 0.410909, 'router_domain_mutual_info_bits': 1.312798} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `c2_supermix_08_prototype_routed_top1_sparse_moe_replay_42` [completed / controlled_experiment] arch=`08_prototype_routed_top1_sparse_moe_replay` seed=`42` metrics={'test_accuracy': 0.48125, 'domain01_retention_accuracy': 0.29375, 'corrupted_test_accuracy': 0.4, 'expected_calibration_error': 0.419216, 'router_domain_mutual_info_bits': 1.310639} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `c2_supermix_07_prototype_routed_soft_moe_replay_4096` [completed / controlled_experiment] arch=`07_prototype_routed_soft_moe_replay` seed=`4096` metrics={'test_accuracy': 0.409375, 'domain01_retention_accuracy': 0.26875, 'corrupted_test_accuracy': 0.3625, 'expected_calibration_error': 0.507679, 'router_domain_mutual_info_bits': 1.336956} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `c2_supermix_07_prototype_routed_soft_moe_replay_2026` [completed / controlled_experiment] arch=`07_prototype_routed_soft_moe_replay` seed=`2026` metrics={'test_accuracy': 0.465625, 'domain01_retention_accuracy': 0.3, 'corrupted_test_accuracy': 0.390625, 'expected_calibration_error': 0.444982, 'router_domain_mutual_info_bits': 1.332845} src=`https://github.com/kai9987kai/SUPERMIX-central`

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
- `hyp_c2_sonapse_engram_protection_local_homeo`: Global multiplicative homeostatic matrix rescaling (not magnitude pruning) causes the -18.9 pp Phase-1 recall drop under 4-phase interference. Locking top-15% high-importance Phase-1 edges while retaining 20% structural pruning achieves 0.8806±0.1031 retention (Hedges' g=+1.90, BH-FDR q=0.0040 vs naive SONAPSE; +8.62 pp over fixed baseline). (supporting=['c2_sonapse_08_repair_memory_protected_subgraph_42', 'c2_sonapse_08_repair_memory_protected_subgraph_137', 'c2_sonapse_08_repair_memory_protected_subgraph_256', 'c2_sonapse_08_repair_memory_protected_subgraph_512', 'c2_sonapse_08_repair_memory_protected_subgraph_1024'])
- `hyp_c2_supermix_prototype_top1_sparse_moe`: End-to-end linear routers suffer router catastrophic forgetting under sequential domain arrival (MI=0.145 bits). EMA context-prototype routing with hard top-1 dispatch raises I(Expert;Domain) to 1.335 bits, beats parameter-matched dense MLP+replay by +6.68 pp (0.4777 vs 0.4109, Hedges' g=+2.08, p=0.00252), lowers ECE to 0.4199, and uses 25% active expert FLOPs. (supporting=['c2_supermix_08_prototype_routed_top1_sparse_moe_replay_42', 'c2_supermix_08_prototype_routed_top1_sparse_moe_replay_137', 'c2_supermix_08_prototype_routed_top1_sparse_moe_replay_256', 'c2_supermix_08_prototype_routed_top1_sparse_moe_replay_512', 'c2_supermix_08_prototype_routed_top1_sparse_moe_replay_1024'])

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