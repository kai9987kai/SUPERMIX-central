# NEXUS Research Context Package (`all_omnis-prime`)
Generated: `2026-11-28T21:04:40.622681+00:00` | Target: `omnis-prime`

## Executive Summary
- Projects: 266 | Experiments: 1605 | Mechanisms: 25 | Failures: 29

## Key Mechanisms
- **Dual-Soma Axonal Grafts & Dendritic Integration** (`mech_sonapse_dual_soma`, confidence=`preliminary`): Two-compartment soma/dendrite state integration enabling local temporal memory buffering.
- **Homeostatic Structural Plasticity & Pruning/Neurogenesis** (`mech_sonapse_homeostatic_plasticity`, confidence=`preliminary`): Hebbian error-modulated weight updates paired with firing-rate homeostatic scaling, magnitude pruning, and sparse regrowth.
- **SONAPSE-SCX Connectome State Exchange** (`mech_sonapse_scx_exchange`, confidence=`engineering_abstraction`): Portable, content-hashed connectome snapshot representation for lineage tracking and cross-lab replay.
- **Computational Imagination & Internal Rollout** (`mech_sonapse_imagination`, confidence=`exploratory`): Internal world-state rollout for predictive error minimisation and planning.
- **Specialist Mixture-of-Experts Routing** (`mech_supermix_moe_routing`, confidence=`preliminary`): Softmax-gated specialist sub-networks with router entropy monitoring to detect routing collapse.
- **Model Grafting & Tethered Continuation** (`mech_supermix_tether_graft`, confidence=`preliminary`): Attaching and fine-tuning specialist modules onto existing checkpoints without overwriting validated weights.
- **Antipode Failure-Guided Diagnostics** (`mech_supermix_antipode_failure`, confidence=`preliminary`): Systematic preservation and diagnostic analysis of failed training runs, correlated specialist errors, and regressions.
- **Dual-Soma / Multi-Compartment Dendrites** (`mech_dual_soma_dendrite`, confidence=`preliminary`): Multi-compartment soma/dendrite integration for local temporal buffering.
- **Neuromodulatory Gating** (`mech_neuromodulation`, confidence=`preliminary`): Global/regional modulatory signals (dopamine/serotonin/ACh analogues) regulating plasticity.
- **Connectome Exchange (SCX)** (`mech_connectome_scx`, confidence=`preliminary`): Portable connectome serialisation and structural lineage exchange.
- **Developmental Morphogenesis** (`mech_morphogenesis`, confidence=`preliminary`): Self-organising developmental growth rules for neural topology.
- **Failure-Guided / Antipode Learning** (`mech_failure_guided`, confidence=`preliminary`): Using correlated errors, negative results, and adversarial diagnostics to guide updates.
- **Structural Pruning & Neurogenesis** (`mech_structural_pruning`, confidence=`preliminary`): Dynamic synapse/neuron elimination and regrowth during development.
- **Neural & Axonal Grafting** (`mech_axonal_graft`, confidence=`preliminary`): Cross-network or cross-connectome grafting of neural sub-circuits.
- **Computational Imagination & Rollout** (`mech_computational_imagination`, confidence=`preliminary`): Internal generative simulation / dream / oneiric rollout for planning.

## Experiment Evidence (with Provenance)
- `repo_pytest_prometheus-alpha_417009e5` [failed / reproducible_experiment] arch=`prometheus-alpha` seed=`None` metrics={'pytest_passed': 20.0, 'pytest_failed': 1.0} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_f73f5c707601` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'config.seed': 102.0, 'config.iterations': 1000.0, 'config.batch': 32.0, 'config.lr': 0.002, 'config.w_memory': 2.0, 'config.w_reflex': 0.1, 'config.w_baseline': 0.3, 'config.w_cr': 0.0, 'config.threads': 1.0, 'seconds': 637.3700232505798, 'history.loss': 0.09743442386388779, 'history.anat': 0.0899411141872406, 'history.mem': 0.0012969350209459662, 'history.reflex': 0.028183087706565857, 'history.base': 0.00693710008636117, 'history.cr': 0.10350960493087769, 'history.di_paired_scored': 1.018336296081543, 'history.it': 999.0, 'history.secs': 637.4, 'n_params': 4368.0} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_7abcf9bed27c` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'config.seed': 100.0, 'config.iterations': 1200.0, 'config.batch': 32.0, 'config.lr': 0.002, 'config.w_memory': 2.0, 'config.w_reflex': 0.1, 'config.w_baseline': 0.3, 'config.threads': 1.0, 'seconds': 800.6816265583038, 'history.loss': 0.8985973596572876, 'history.anat': 0.2062501758337021, 'history.mem': 0.3299294412136078, 'history.reflex': 0.05512043461203575, 'history.base': 0.08992072939872742, 'history.di_paired_scored': 0.004633415024727583, 'history.it': 1199.0, 'history.secs': 800.7, 'n_params': 4368.0} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_bb4394b80355` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'config.seed': 102.0, 'config.iterations': 1500.0, 'config.batch': 32.0, 'config.lr': 0.002, 'config.w_memory': 2.0, 'config.w_reflex': 0.1, 'config.w_baseline': 0.3, 'config.w_cr': 0.0, 'config.threads': 1.0, 'seconds': 974.3901519775391, 'history.loss': 0.2191569209098816, 'history.anat': 0.17095278203487396, 'history.mem': 0.01325861643999815, 'history.reflex': 0.07437577843666077, 'history.base': 0.047497786581516266, 'history.cr': 0.20956705510616302, 'history.di_paired_scored': 0.8512042164802551, 'history.it': 1499.0, 'history.secs': 974.4, 'n_params': 4368.0} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_a3ffd555c695` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'config.seed': 100.0, 'config.iterations': 1200.0, 'config.batch': 32.0, 'config.lr': 0.002, 'config.w_memory': 2.0, 'config.w_reflex': 0.1, 'config.w_baseline': 0.3, 'config.threads': 1.0, 'seconds': 809.4637773036957, 'history.loss': 0.4347807466983795, 'history.anat': 0.21050933003425598, 'history.mem': 0.09680438041687012, 'history.reflex': 0.06355869024991989, 'history.base': 0.08102261275053024, 'history.di_paired_scored': 0.589937150478363, 'history.it': 1199.0, 'history.secs': 809.5, 'n_params': 4368.0} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_644ec64cda9d` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'cases.T': 110.0, 'cases.cut_at': 72.0, 'cases.states.t': 109.0} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_23aebce5731e` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'S102.H8.test.mean': 0.39011055398441385, 'S102.H8.test.p': 0.0015998400159984002, 'S102.H8.test.n': 32.0, 'S102.H8.test.favoured_mean': 0.8326058356324211, 'S102.H8.test.other_mean': 0.4424952816480072, 'S102.H8.cycles.cycle': 4.0, 'S102.H8.cycles.favoured': 0.8326058356324211, 'S102.H8.cycles.other': 0.4424952816480072, 'S102.H9.test.n': 32.0, 'S102.H9.test.mean': 0.539260986915906, 'S102.H9.test.d_z': 0.732027206572852, 'S102.H9.test.frac_positive': 0.625, 'S102.H9.test.p': 9.999000099990002e-05, 'S102.H9.memory_kept': 0.8009718161338242, 'S102.H9.memory_extinguished': 0.2617108292179182, 'S102.H9.extinguished_fraction': 0.6732583794506544, 'S102.H10.test.n': 32.0, 'S102.H10.test.mean': -0.652991792478133, 'S102.H10.test.d_z': -1.8692402294075148, 'S102.H10.test.frac_positive': 0.0625, 'S102.H10.test.p': 1.0, 'S102.H10.extinguished_intact': 0.2617108292179182, 'S102.H10.extinguished_regrown': -0.3912809632602148, 'S102.H10.kept_regrown': 0.4727844036533497, 'S102.H11.test.n': 32.0} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_ea21d3f23c58` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'rule_seed': 102.0, 'n': 32.0, 'alpha': 0.05, 'sesoi': 0.1, 'H1.test.n': 32.0, 'H1.test.mean': 0.8444629770237952, 'H1.test.d_z': 3.954438443503953, 'H1.test.frac_positive': 1.0, 'H1.test.p': 9.999000099990002e-05, 'H1.paired.plus': 0.8503891658037901, 'H1.paired.minus': 0.012120430801587645, 'H1.paired.di': 0.8382687345147133, 'H1.unpaired.plus': 0.15232202992774546, 'H1.unpaired.minus': 0.1585162730771117, 'H1.unpaired.di': -0.00619424250908196, 'H2.test.n': 32.0, 'H2.test.mean': 0.7138046709005721, 'H2.test.d_z': 2.21358209789846, 'H2.test.frac_positive': 1.0, 'H2.test.p': 9.999000099990002e-05, 'H2.intact_memory': 0.8523155951406807, 'H2.retention': 0.8374886896006563, 'H2.regrown.plus': 0.7183654105756432, 'H2.regrown.minus': -0.014383445774001302, 'H2.regrown.di': 0.7327488561859354} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_b5208b0aa34d` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'rule_seed': 102.0, 'n': 32.0, 'alpha': 0.05, 'sesoi': 0.1, 'H1.test.n': 32.0, 'H1.test.mean': 0.5970707517117262, 'H1.test.d_z': 2.7618503489084234, 'H1.test.frac_positive': 1.0, 'H1.test.p': 9.999000099990002e-05, 'H1.paired.plus': 0.7835473939776421, 'H1.paired.minus': 0.18082992566633038, 'H1.paired.di': 0.6027174666523933, 'H1.unpaired.plus': 0.17106228251941502, 'H1.unpaired.minus': 0.16541556746233255, 'H1.unpaired.di': 0.005646714940667152, 'H2.test.n': 32.0, 'H2.test.mean': 0.0012402893044054508, 'H2.test.d_z': 0.09732817003123939, 'H2.test.frac_positive': 0.53125, 'H2.test.p': 0.28717128287171284, 'H2.intact_memory': 0.6069077898282558, 'H2.retention': 0.0020436206705411225, 'H2.regrown.plus': 0.2847828173544258, 'H2.regrown.minus': 0.2867208814714104, 'H2.regrown.di': -0.0019380636513233185} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_59cffcfb7bde` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'rule_seed': 100.0, 'n': 32.0, 'alpha': 0.05, 'sesoi': 0.1, 'H1.test.n': 32.0, 'H1.test.mean': 0.4385297691915184, 'H1.test.d_z': 2.7562151513608573, 'H1.test.frac_positive': 1.0, 'H1.test.p': 9.999000099990002e-05, 'H1.paired.plus': 0.7066476698964834, 'H1.paired.minus': 0.2900009136646986, 'H1.paired.di': 0.41664675530046225, 'H1.unpaired.plus': 0.22802915261127055, 'H1.unpaired.minus': 0.24991216696798801, 'H1.unpaired.di': -0.02188301389105618, 'H2.test.n': 32.0, 'H2.test.mean': -0.008245059754699469, 'H2.test.d_z': -0.38348152084384, 'H2.test.frac_positive': 0.3125, 'H2.test.p': 0.9841015898410159, 'H2.intact_memory': 0.4425962173845619, 'H2.retention': -0.018628852734942202, 'H2.regrown.plus': 0.24386906158179045, 'H2.regrown.minus': 0.2560925609432161, 'H2.regrown.di': -0.012223499361425638} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_773b7e9281fb` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'config.seed': 1.0, 'config.iterations': 1000.0, 'config.batch': 32.0, 'config.lr': 0.002, 'config.w_memory': 2.0, 'config.w_reflex': 0.1, 'config.w_baseline': 0.3, 'config.w_cr': 0.0, 'config.threads': 1.0, 'seconds': 2133.4813356399536, 'history.loss': 0.12831595540046692, 'history.anat': 0.1238289475440979, 'history.mem': 0.001292424974963069, 'history.di_stress': 0.9990228414535522, 'history.di_wound': 0.9881169199943542, 'history.it': 999.0, 'history.secs': 2133.5, 'n_params': 4368.0} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_30eeadee951c` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'config.seed': 0.0, 'config.iterations': 1000.0, 'config.batch': 32.0, 'config.lr': 0.002, 'config.w_memory': 2.0, 'config.w_reflex': 0.1, 'config.w_baseline': 0.3, 'config.w_cr': 0.0, 'config.threads': 1.0, 'seconds': 2120.9897332191467, 'history.loss': 0.16580666601657867, 'history.anat': 0.16131608188152313, 'history.mem': 0.0014540698612108827, 'history.di_stress': 1.0027705430984497, 'history.di_wound': 0.9857786893844604, 'history.it': 999.0, 'history.secs': 2121.0, 'n_params': 4368.0} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_ca2e5111ab5b` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'config.seed': 1.0, 'config.iterations': 2000.0, 'config.batch': 32.0, 'config.lr': 0.002, 'config.w_memory': 2.0, 'config.w_reflex': 0.1, 'config.w_baseline': 0.3, 'config.w_cr': 0.0, 'config.threads': 1.0, 'seconds': 1253.2870559692383, 'history.loss': 0.13757668435573578, 'history.anat': 0.13382476568222046, 'history.mem': 0.0008751674322411418, 'history.reflex': 0.016877761110663414, 'history.base': 0.0010460058692842722, 'history.cr': 0.0709463357925415, 'history.di_paired_scored': 0.9972938895225525, 'history.it': 1999.0, 'history.secs': 1253.3, 'n_params': 4368.0} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_5e08d46642f3` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'config.seed': 0.0, 'config.iterations': 2000.0, 'config.batch': 32.0, 'config.lr': 0.002, 'config.w_memory': 2.0, 'config.w_reflex': 0.1, 'config.w_baseline': 0.3, 'config.w_cr': 0.0, 'config.threads': 1.0, 'seconds': 1247.465759754181, 'history.loss': 0.18525440990924835, 'history.anat': 0.18251922726631165, 'history.mem': 0.0005566038307733834, 'history.reflex': 0.013703975826501846, 'history.base': 0.0008386100525967777, 'history.cr': 0.06727713346481323, 'history.di_paired_scored': 1.0026130676269531, 'history.it': 1999.0, 'history.secs': 1247.5, 'n_params': 4368.0} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_96d0d5e19a15` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'config.seed': 1.0, 'config.iterations': 1000.0, 'config.batch': 32.0, 'config.lr': 0.002, 'config.w_memory': 2.0, 'config.w_reflex': 0.1, 'config.w_baseline': 0.3, 'config.w_cr': 0.0, 'config.threads': 1.0, 'seconds': 2131.673822402954, 'history.loss': 0.29107752442359924, 'history.anat': 0.2858021557331085, 'history.mem': 0.0014411390293389559, 'history.di_stress': 1.0064042806625366, 'history.di_wound': 0.978985607624054, 'history.it': 999.0, 'history.secs': 2131.7, 'n_params': 4368.0} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_0da658362e0f` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'config.seed': 0.0, 'config.iterations': 1000.0, 'config.batch': 32.0, 'config.lr': 0.002, 'config.w_memory': 2.0, 'config.w_reflex': 0.1, 'config.w_baseline': 0.3, 'config.w_cr': 0.0, 'config.threads': 1.0, 'seconds': 2047.641644001007, 'history.loss': 0.1747296303510666, 'history.anat': 0.1683262437582016, 'history.mem': 0.0021840380504727364, 'history.di_stress': 1.0086342096328735, 'history.di_wound': 0.9919997453689575, 'history.it': 999.0, 'history.secs': 2047.6, 'n_params': 4368.0} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_6253cb7deca9` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'config.seed': 1.0, 'config.iterations': 2000.0, 'config.batch': 32.0, 'config.lr': 0.002, 'config.w_memory': 2.0, 'config.w_reflex': 0.1, 'config.w_baseline': 0.3, 'config.w_cr': 0.0, 'config.threads': 1.0, 'seconds': 1415.2405796051025, 'history.loss': 0.21624110639095306, 'history.anat': 0.18383781611919403, 'history.mem': 0.015558191575109959, 'history.di_posterior': 0.955775797367096, 'history.it': 1999.0, 'history.secs': 1415.2, 'n_params': 4368.0} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_3acca3797717` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'config.seed': 0.0, 'config.iterations': 2000.0, 'config.batch': 32.0, 'config.lr': 0.002, 'config.w_memory': 2.0, 'config.w_reflex': 0.1, 'config.w_baseline': 0.3, 'config.w_cr': 0.0, 'config.threads': 1.0, 'seconds': 1419.1818659305573, 'history.loss': 0.2118595987558365, 'history.anat': 0.20583702623844147, 'history.mem': 0.002443370409309864, 'history.di_posterior': 0.9884924292564392, 'history.it': 1999.0, 'history.secs': 1419.2, 'n_params': 4368.0} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_f0479b819c1a` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'config.seed': 1.0, 'config.iterations': 3000.0, 'config.batch': 32.0, 'config.lr': 0.002, 'config.w_memory': 2.0, 'config.w_reflex': 0.1, 'config.w_baseline': 0.3, 'config.w_cr': 0.0, 'config.threads': 1.0, 'seconds': 1917.1118474006653, 'history.loss': 0.13681761920452118, 'history.anat': 0.13064150512218475, 'history.mem': 0.0009752115001901984, 'history.reflex': 0.02519679069519043, 'history.base': 0.005686678923666477, 'history.cr': 0.1301112174987793, 'history.di_paired_scored': 0.9928558468818665, 'history.it': 2999.0, 'history.secs': 1917.1, 'n_params': 4368.0} src=`https://github.com/kai9987kai/prometheus-alpha`
- `hist_2f386f37b114` [completed / raw_experimental_artifact] arch=`prometheus-alpha` seed=`None` metrics={'config.seed': 0.0, 'config.iterations': 3000.0, 'config.batch': 32.0, 'config.lr': 0.002, 'config.w_memory': 2.0, 'config.w_reflex': 0.1, 'config.w_baseline': 0.3, 'config.w_cr': 0.0, 'config.threads': 1.0, 'seconds': 1913.4443571567535, 'history.loss': 0.12414064258337021, 'history.anat': 0.11797656863927841, 'history.mem': 0.0014629673678427935, 'history.reflex': 0.02163996361196041, 'history.base': 0.0035804701037704945, 'history.cr': 0.20325326919555664, 'history.di_paired_scored': 1.0130428075790405, 'history.it': 2999.0, 'history.secs': 1913.4, 'n_params': 4368.0} src=`https://github.com/kai9987kai/prometheus-alpha`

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
    "Dual-Soma Axonal Grafts & Dendritic Integration",
    "Homeostatic Structural Plasticity & Pruning/Neurogenesis",
    "SONAPSE-SCX Connectome State Exchange",
    "Computational Imagination & Internal Rollout",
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
    "Specialist Mixture-of-Experts Routing",
    "Model Grafting & Tethered Continuation",
    "Antipode Failure-Guided Diagnostics",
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