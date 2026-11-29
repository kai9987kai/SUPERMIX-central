# NEXUS Research Context Package (`supermix_general`)
Generated: `2026-11-29T10:32:43.359634+00:00` | Target: `supermix`

## Executive Summary
- Projects: 22 | Experiments: 717 (Failed: 21) | Failure Diagnostics: 45 | Mechanisms: 4

## Key Mechanisms
- **Failure-Guided / Antipode Learning** (`mech_failure_guided`, confidence=`preliminary`): Using correlated errors, negative results, and adversarial diagnostics to guide updates.
- **Multimodal Representation Fusion** (`mech_multimodal_fusion`, confidence=`preliminary`): Cross-modal alignment and fusion across vision/text/sequence specialists.
- **Mixture-of-Experts (MoE) Routing** (`mech_moe_routing`, confidence=`preliminary`): Sparse or soft gating across specialist sub-networks.
- **Knowledge Distillation & Grafting** (`mech_model_distillation`, confidence=`preliminary`): Transferring representations from teacher/specialist models into compact targets.

## Experiment Evidence (with Provenance)
- `c2_orig_Supermix-Poseidon_42_ba2b2` [completed / controlled_experiment] arch=`Supermix-Poseidon` seed=`42` metrics={} src=`https://github.com/kai9987kai/Supermix-Poseidon`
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
- `c2_supermix_07_prototype_routed_soft_moe_replay_1729` [completed / controlled_experiment] arch=`07_prototype_routed_soft_moe_replay` seed=`1729` metrics={'test_accuracy': 0.41875, 'domain01_retention_accuracy': 0.3, 'corrupted_test_accuracy': 0.403125, 'expected_calibration_error': 0.482952, 'router_domain_mutual_info_bits': 1.355486} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `c2_supermix_07_prototype_routed_soft_moe_replay_1024` [completed / controlled_experiment] arch=`07_prototype_routed_soft_moe_replay` seed=`1024` metrics={'test_accuracy': 0.4125, 'domain01_retention_accuracy': 0.2875, 'corrupted_test_accuracy': 0.403125, 'expected_calibration_error': 0.494644, 'router_domain_mutual_info_bits': 1.332487} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `c2_supermix_07_prototype_routed_soft_moe_replay_512` [completed / controlled_experiment] arch=`07_prototype_routed_soft_moe_replay` seed=`512` metrics={'test_accuracy': 0.484375, 'domain01_retention_accuracy': 0.28125, 'corrupted_test_accuracy': 0.403125, 'expected_calibration_error': 0.425592, 'router_domain_mutual_info_bits': 1.353965} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `c2_supermix_07_prototype_routed_soft_moe_replay_256` [completed / controlled_experiment] arch=`07_prototype_routed_soft_moe_replay` seed=`256` metrics={'test_accuracy': 0.434375, 'domain01_retention_accuracy': 0.26875, 'corrupted_test_accuracy': 0.403125, 'expected_calibration_error': 0.481143, 'router_domain_mutual_info_bits': 1.347285} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `c2_supermix_07_prototype_routed_soft_moe_replay_137` [completed / controlled_experiment] arch=`07_prototype_routed_soft_moe_replay` seed=`137` metrics={'test_accuracy': 0.471875, 'domain01_retention_accuracy': 0.275, 'corrupted_test_accuracy': 0.390625, 'expected_calibration_error': 0.443337, 'router_domain_mutual_info_bits': 1.312798} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `c2_supermix_07_prototype_routed_soft_moe_replay_42` [completed / controlled_experiment] arch=`07_prototype_routed_soft_moe_replay` seed=`42` metrics={'test_accuracy': 0.428125, 'domain01_retention_accuracy': 0.275, 'corrupted_test_accuracy': 0.38125, 'expected_calibration_error': 0.47547, 'router_domain_mutual_info_bits': 1.310639} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `c2_supermix_06_specialised_moe_replay_antiforget_4096` [completed / controlled_experiment] arch=`06_specialised_moe_replay_antiforget` seed=`4096` metrics={'test_accuracy': 0.346875, 'domain01_retention_accuracy': 0.2625, 'corrupted_test_accuracy': 0.334375, 'expected_calibration_error': 0.538516, 'router_domain_mutual_info_bits': 0.160563, 'correlated_expert_error_rate': 0.58125} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `c2_supermix_06_specialised_moe_replay_antiforget_2026` [completed / controlled_experiment] arch=`06_specialised_moe_replay_antiforget` seed=`2026` metrics={'test_accuracy': 0.375, 'domain01_retention_accuracy': 0.30625, 'corrupted_test_accuracy': 0.321875, 'expected_calibration_error': 0.505211, 'router_domain_mutual_info_bits': 0.249515, 'correlated_expert_error_rate': 0.63125} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `c2_supermix_06_specialised_moe_replay_antiforget_1729` [completed / controlled_experiment] arch=`06_specialised_moe_replay_antiforget` seed=`1729` metrics={'test_accuracy': 0.3875, 'domain01_retention_accuracy': 0.30625, 'corrupted_test_accuracy': 0.35, 'expected_calibration_error': 0.508441, 'router_domain_mutual_info_bits': 0.110199, 'correlated_expert_error_rate': 0.646875} src=`https://github.com/kai9987kai/SUPERMIX-central`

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
- `hyp_supermix_router_entropy`: Maintaining normalised expert utilisation entropy above 0.7 prevents specialist routing collapse and reduces validation loss variance across seeds. (supporting=['exp_supermix_2026_f88cf293', 'exp_supermix_137_476bad83', 'exp_supermix_42_3a36b9e0', 'orig_NexusSearch_42_a1bfa5', 'orig_Supermix-Poseidon_42_295b21'])
- `hyp_c2_supermix_prototype_top1_sparse_moe`: End-to-end linear routers suffer router catastrophic forgetting under sequential domain arrival (MI=0.145 bits). EMA context-prototype routing with hard top-1 dispatch raises I(Expert;Domain) to 1.335 bits, beats parameter-matched dense MLP+replay by +6.68 pp (0.4777 vs 0.4109, Hedges' g=+2.08, p=0.00252), lowers ECE to 0.4199, and uses 25% active expert FLOPs. (supporting=['c2_supermix_08_prototype_routed_top1_sparse_moe_replay_42', 'c2_supermix_08_prototype_routed_top1_sparse_moe_replay_137', 'c2_supermix_08_prototype_routed_top1_sparse_moe_replay_256', 'c2_supermix_08_prototype_routed_top1_sparse_moe_replay_512', 'c2_supermix_08_prototype_routed_top1_sparse_moe_replay_1024'])