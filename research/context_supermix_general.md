# NEXUS Research Context Package (`supermix_general`)
Generated: `2026-11-28T20:11:53.756422+00:00` | Target: `supermix`

## Executive Summary
- Projects: 22 | Experiments: 91 | Mechanisms: 7 | Failures: 18

## Key Mechanisms
- **Specialist Mixture-of-Experts Routing** (`mech_supermix_moe_routing`, confidence=`preliminary`): Softmax-gated specialist sub-networks with router entropy monitoring to detect routing collapse.
- **Model Grafting & Tethered Continuation** (`mech_supermix_tether_graft`, confidence=`preliminary`): Attaching and fine-tuning specialist modules onto existing checkpoints without overwriting validated weights.
- **Antipode Failure-Guided Diagnostics** (`mech_supermix_antipode_failure`, confidence=`preliminary`): Systematic preservation and diagnostic analysis of failed training runs, correlated specialist errors, and regressions.
- **Failure-Guided / Antipode Learning** (`mech_failure_guided`, confidence=`preliminary`): Using correlated errors, negative results, and adversarial diagnostics to guide updates.
- **Knowledge Distillation & Grafting** (`mech_model_distillation`, confidence=`preliminary`): Transferring representations from teacher/specialist models into compact targets.
- **Mixture-of-Experts (MoE) Routing** (`mech_moe_routing`, confidence=`preliminary`): Sparse or soft gating across specialist sub-networks.
- **Multimodal Representation Fusion** (`mech_multimodal_fusion`, confidence=`preliminary`): Cross-modal alignment and fusion across vision/text/sequence specialists.

## Experiment Evidence (with Provenance)
- `exp_supermix_2026_f88cf293` [completed / controlled_experiment] arch=`supermix_moe_continual` seed=`2026` metrics={'train_loss': 0.003053, 'val_loss': 0.370646, 'test_accuracy': 0.9, 'expert_utilisation_entropy': 0.971677} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `exp_supermix_137_476bad83` [completed / controlled_experiment] arch=`supermix_moe_continual` seed=`137` metrics={'train_loss': 0.003545, 'val_loss': 0.388645, 'test_accuracy': 0.84, 'expert_utilisation_entropy': 0.973311} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `exp_supermix_42_3a36b9e0` [completed / controlled_experiment] arch=`supermix_moe_continual` seed=`42` metrics={'train_loss': 0.003331, 'val_loss': 0.420442, 'test_accuracy': 0.82, 'expert_utilisation_entropy': 0.983147} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `orig_OmniForge_42_479b09` [failed / negative_result] arch=`OmniForge` seed=`42` metrics={} src=`https://github.com/kai9987kai/OmniForge`
- `orig_Omega-Chat_42_e6417a` [failed / negative_result] arch=`Omega-Chat` seed=`42` metrics={} src=`https://github.com/kai9987kai/Omega-Chat`
- `orig_Num-Network_42_4e9138` [failed / reproducible_experiment] arch=`Num-Network` seed=`42` metrics={} src=`https://github.com/kai9987kai/Num-Network`
- `orig_NexusSearch_42_a1bfa5` [completed / reproducible_experiment] arch=`NexusSearch` seed=`42` metrics={} src=`https://github.com/kai9987kai/NexusSearch`
- `orig_Supermix-Tether_42_dec69e` [failed / negative_result] arch=`Supermix-Tether` seed=`42` metrics={} src=`https://github.com/kai9987kai/Supermix-Tether`
- `orig_Supermix-Poseidon_42_295b21` [completed / reproducible_experiment] arch=`Supermix-Poseidon` seed=`42` metrics={} src=`https://github.com/kai9987kai/Supermix-Poseidon`
- `orig_Supermix-Expanse-v2_42_6b4f60` [failed / negative_result] arch=`Supermix-Expanse-v2` seed=`42` metrics={} src=`https://github.com/kai9987kai/Supermix-Expanse-v2`
- `orig_Supermix-expanse_42_47cb52` [failed / negative_result] arch=`Supermix-expanse` seed=`42` metrics={} src=`https://github.com/kai9987kai/Supermix-expanse`
- `orig_supermix-archimedes_42_89b824` [failed / negative_result] arch=`supermix-archimedes` seed=`42` metrics={} src=`https://github.com/kai9987kai/supermix-archimedes`
- `orig_SUPERMIX-ANTIPODE_42_c98ebe` [failed / negative_result] arch=`SUPERMIX-ANTIPODE` seed=`42` metrics={} src=`https://github.com/kai9987kai/SUPERMIX-ANTIPODE`
- `orig_Supermix-Aether_42_ef6429` [completed / reproducible_experiment] arch=`Supermix-Aether` seed=`42` metrics={} src=`https://github.com/kai9987kai/Supermix-Aether`
- `orig_Supermix_42_ca7ba2` [failed / reproducible_experiment] arch=`Supermix` seed=`42` metrics={} src=`https://github.com/kai9987kai/Supermix`
- `exp_supermix_42_03e3fc46` [completed / controlled_experiment] arch=`supermix_moe_continual` seed=`42` metrics={'train_loss': 0.21265, 'val_loss': 0.421733, 'test_accuracy': 0.81, 'expert_utilisation_entropy': 0.98269} src=`https://github.com/kai9987kai/SUPERMIX-central`
- `hist_22e05e14751c` [completed / raw_experimental_artifact] arch=`NexusSearch` seed=`None` metrics={'files': 197.0} src=`https://github.com/kai9987kai/NexusSearch`
- `hist_9fd81b0231e9` [completed / raw_experimental_artifact] arch=`NexusSearch` seed=`None` metrics={'files': 197.0} src=`https://github.com/kai9987kai/NexusSearch`
- `hist_651735e6f21d` [completed / raw_experimental_artifact] arch=`NexusSearch` seed=`None` metrics={'files': 193.0} src=`https://github.com/kai9987kai/NexusSearch`
- `hist_69c1531ac6a0` [completed / raw_experimental_artifact] arch=`Supermix-Poseidon` seed=`None` metrics={'training_death_labels': 21.0} src=`https://github.com/kai9987kai/Supermix-Poseidon`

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