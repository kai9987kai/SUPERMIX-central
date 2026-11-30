# Shared and related research repositories — Campaign III (2026-11-30)

The 47 repositories still listed as needing a scientific execution were each inspected from their file tree and README (`research/campaign_iii/portfolio_overrides.json` records every disposition and its reason). Research projects were run with their own native protocol from a fresh copy at a pinned commit (`native_protocol.py`). Raw receipts are under `campaign_iii/shared/` on Hugging Face.

## Dispositions (47 repositories)

| Outcome | Count | Repositories |
|---|---|---|
| Native experiment run (below) | 15 | GhostInTheMachine, FAULTLINE, COUNTERFORM, CROSSWIRE, morpheus, prometheus-alpha, QuantumBot, Evolution-Paradox, NeuroBoxingSimulator, NeuroEvolution-Simulation, fluid-dynamics-bot-evolution, EcoSim, OMNIS-COGNITIVE, plus Supermix-expanse / supermix-archimedes carried as blocked |
| Training not applicable (tools, games, UI) | 21 | sitemap/SEO generators, NexusSearch, Omega-Chat, PyCMD, AURA-PCB, androidClone, ClayOS, Neon-Bio-OS, Flappy-bird, PinBall, Small Basic examples, Unity camera, animation builder, Stick-Figure, grid builder, NexusBioTwin, OmniForge, Atom-Sim, FLIPPER-ONE, Agent-Mouse-Simulation (drives the real desktop mouse; unsafe headless) |
| Deterministic tool, no learning endpoint | 7 | Marsgearboxsim, GutLining-Sim, EcoWorld-Simulation, plant-ecosystem-sim, NeuroPulse-CableLab, Num-Network, EvolvedNeuralNetworks |
| Blocked, reason recorded | 6 | didactic-lamp (no C++ compiler), Causeway (server only), MOLT (browser JS, no API), NEUROHIVE (GUI, no batch mode), supermix-archimedes (missing fly log), Supermix-expanse (not attempted) |

## Results

| Repository | Protocol | Result | Label |
|---|---|---|---|
| Evolution-Paradox | preregistered primary (12 pairs), every stage rerun fresh, native `analyze.py` | Diversity − rigid preservation: **−0.22 organisms** [−1.07, +0.80], sign-flip p = 0.693, 482 worlds. **Identical to the published RESULTS.md.** | Exact reproduction; preregistered null |
| GhostInTheMachine v8 | locked confirmatory studies N, O, P | All runs reproduce: N 384/384 and P 384/384 to 6 d.p., O 240/240 to 4 d.p. Blinding codes regenerate each run, so files differ byte-wise. | Exact reproduction |
| morpheus | preregistered H1, 128 tissues | Regeneration loss with the cell self-model (author) 0.00287, zeroed 0.00290, transplanted 0.00288; all CIs overlap. **The per-cell self-model does not affect regeneration.** | Null |
| prometheus-alpha | run2 (regeneration memory), rules E0 and S0 | E0: H10, H11, H12 supported (Holm p ≤ 0.0005); H9, H13 not. S0: H11, H12, H13 supported; H8, H9, H10 not. The tool labels both runs EXPLORATORY. | Exploratory; rule-dependent |
| FAULTLINE | joint-failure ensemble selection; default seeds 4100–4107 + new 4200–4207 (8 seeds × 4 conditions × 64 cases each) | On both panels, selecting for joint worst-condition error cuts test worst-group error from ≈ 0.47 (accuracy selection) to **0.18–0.20**, at a higher mean error (0.12–0.14 vs 0.08–0.09 pooled). | Replicated robustness / average trade-off |
| QuantumBot | benchmark, 5 seeds × 20 generations, paired vs random | Quantum circuit 93.9 [90.5, 96.9] ≈ **linear 92.0** [82.8, 99.2] ≈ greedy 88.3 ≫ MLP 43.9. The "significant" effect holds only against random and MLP. Ablation (stdout table; JSON write failed): removing output scaling or a fixed-sign init collapses fitness to 3.5; ring entanglement, sequential layout and zero-state init drop it to ≈ 23. | **No quantum advantage** over a linear controller |
| fluid-dynamics-bot-evolution | headless neuroevolution, 3 seeds, scored on 5 held-out world seeds | Evolved bots beat random baselines on every seed but **lose to the hand-coded direct-target controller on all 3** (166 vs 200, 208 vs 484, 222 vs 289). 0 successes. | Held-out; evolution < simple heuristic |
| NeuroBoxingSimulator | masked-PPO self-play, 320 episodes, seeds 7–9 | Score vs tactical baseline 83.0 %, 80.5 %, 78.5 %. | Replicated learning (training-time opponent) |
| NeuroEvolution-Simulation | headless, seeds 7–9, 20 generations | Population mean fitness rises on every seed (final 174, 241, 197). | Learning occurs (in-sample) |
| COUNTERFORM | benchmark, default seeds 11, 23 + new 101, 202, 303 | The counterform strategy equals random/active acquisition in one world (26.8 %) and is +2.2 pp in the other (31.7 vs 29.6 %). The tool calls this a descriptive pilot. | No advantage shown |
| CROSSWIRE | budgeted finite-interface study | Single parent cluster, Δ = −1.0, tool-labelled exploratory with no confirmatory claim. | Too small to interpret |
| EcoSim, OMNIS-COGNITIVE | `ecosim.cli` seeds 7–9; `benchmarks/suite.py` | Exited cleanly with no output: the invoked modules perform no work when launched. | **No measurements produced**; needs the correct entry point |

## Driver fixes during this batch

- Results folders are now created before the run, because tools that write into them failed.
- Required output flags were added for morpheus (`--out`) and fluid-dynamics (`--evaluation-json`).
- Every failed attempt is kept in the database with its reason and is superseded by a `_retry` record.

## Triage of the 65 previously unverified repositories (2026-11-30)

Every repository was reviewed from its file tree and README, and each disposition and reason is in `portfolio_overrides.json`. **All 173 non-unrelated repositories now carry a source-based disposition. None remains "unverified".**

| Outcome | Count | Notes |
|---|---|---|
| Native experiment run | 2 | Evo-OMEGA, DIAMOND-SIM (below) |
| Training not applicable | ≈ 46 | Visualisers, art/audio generators, CAD/UV/3D editors, notes, timeline and task-manager apps, a Gemini chat app, Scribble Diffusion, Unity/Roblox scripts, an Android app, a PyQt browser, File-Sorter, MalDuino HID scripts, the personal website hub, the NeuroDSL sandboxes, the Italtensor and SYNAPSE-ATLAS workbenches, two compilers/planners, and an analysis workflow |
| Deterministic tool, no learning endpoint | 10 | Cardiovascular, protein-folding, respiratory-heuristic, gearbox/generator and particle simulators; Neuro-Forge morphology generator; Hybrid-Intel-Studio; brain-stim docs |
| Blocked, reason recorded | 5 | MEMORY-CARRIER-OBSERVATORY (browser-only research, needs a bridge), CIFAR-100 (dataset + training budget; repo commits a full venv), FIELDLEDGER (no COBOL compiler), Race-ai (turtle GUI), NEUROWEAVE-ANALOG (documentation only) |

| Repository | Protocol | Result | Label |
|---|---|---|---|
| DIAMOND-SIM | `compare-original.cjs`, fixed protocol (reads the original through `git show`, so run in the pinned clone) | **1,817/1,817 fields identical** to `docs/benchmarks/original-vs-v3.json`; favours the current core over the frozen original. | Exact reproduction |
| DIAMOND-SIM | `benchmark.cjs`, default 5 seeds, beam planner vs baseline | Δ +2.03 extrinsic reward, 95 % CI [−4.46, +11.71] | No reliable difference |
| Evo-OMEGA | `omega.py experiment`: baselines, ablation, gen_001, gen_002_topology, gen_003_lesion_repair; seeds 11, 29, 47 (default) + 101, 202 | The tool labels 18–43 metrics "supported" per protocol. **Every such label has perm p ≥ 0.0625**, the smallest p a 5-pair sign-flip test can reach, and each protocol tests 68–136 metrics without multiplicity correction. | **Descriptive only.** No result reaches α = 0.05. More seeds are needed (≥ 6 pairs to reach p < 0.05 at all, more after correction). |

One driver error: `--output` was placed after the `--` separator in the first Evo-OMEGA submissions, so those jobs failed. They were requeued with the corrected order.

## Blocked repositories worked through (2026-11-30)

The 44 repositories recorded as blocked were re-examined from source. Most "Web/HTML lab only" labels had come from an automated audit on 2026-11-28 that never opened the code. New drivers, all calling only each repository's own code:
- `js_study.mjs` imports a lab's exported study function in Node.
- `py_call.py` calls a repository's own library function.
- `html_lab_bridge.py --lab expr [--serve]` invokes a page's own function and waits for its own completion signal; it serves ES-module pages over local HTTP.

Installs and downloads, all approved: LLVM and QEMU (winget); the Supermix-expanse v1 checkpoint (599 MB, from the user's own HF repo). GCC 15.2 and GnuCOBOL 3.2 turned out to be already present in MSYS2 UCRT64, so the earlier "no compiler" labels were wrong. CIFAR-100 needed no download (see below).

| Repository | Protocol | Result | Label |
|---|---|---|---|
| Supermix-expanse v1 vs v3 | native `compare_models.py`, v1 held-out dev split, per-character loss, 60 generation items per family | v3 is better on replay (0.033 vs 0.166 nats/char), fly (0.31 vs 0.39), code (0.51 vs 1.18) and connectome (0.13 vs 0.18); exact-answer accuracy 0.35 vs 0.18; connectome F1 0.81 vs 0.65. **v3 regresses on bio:** loss 1.37 vs 1.00, generation F1 0.21 vs 0.30. Code pass rate is 0 for both. | Held-out; improvement with a bio regression |
| CIFAR-100 (repo) | held-out evaluation of committed `student_final.pth` on the 10,000-image CIFAR-10 test batch (ResNet-18 reproduced exactly, since no ARM64 torchvision wheel exists; `strict=True` weight load) | **64.1 %** top-1 [63.1, 65.0] vs 10 % chance. Protocol defects: training loads `cifar10` despite the CIFAR-100 naming; the teacher's 100-class head is untrained; the committed student has a 10-way head (from an older script version). | Held-out; pipeline mislabelled |
| FIELDLEDGER | built from COBOL with GnuCOBOL 3.2 (28 modules); verify + `analyze baci` + `report` on the wetland demo | Manifest verified (5/5 SHA-256). `baci-results.csv` is identical in content to the archived output (line endings only): BACI = 6.0 detections/h, CI correctly withheld (< 5 sites per group). | Exact reproduction |
| didactic-lamp | C++17 simulator built with GCC 15.2; README protocol: resource recovery 0 vs 0.002, 10 paired seeds | Mean population +3.47 [1.65, 5.89]; final population −0.1 [−0.3, 0.0]; persistence +5.1 [−90.7, +90.6] | Supported on mean population only |
| Envo-agent-os | bootable x86 ISO booted under QEMU i386, 5 seeds × 2,000 frames, decoded telemetry | 36–71 forager generations, 705–1,299 replacements, consistent accounting on every seed | Descriptive (no control arm) |
| DIAMOND-SIM | `compare-original.cjs` in the pinned clone (reads history) | 1,817/1,817 fields identical to the archived receipt | Exact reproduction |
| MOLT | `runStudy` (16 replicates), default seed 82417 + new 1001, 2002 | Distributed vs central cue trace: choice +0.34 / +0.32 / +0.35 and survival +0.53 / +0.52 / +0.60, all CIs exclude 0. The "retention" field is constant at 100 on every seed (a units/scaling defect in the lab). | Replicated (3 seeds) |
| MEMORY-CARRIER-OBSERVATORY | preregistered carrier-removal factorial, seeds 1, 2 (24 runs each) | Removing the **neural** carrier hurts transfer most (−0.08 to −0.21); tissue, habitat and colony removals are small (−0.06 to +0.03). The same ordering holds on both seeds. | Replicated ordering |
| OMNIS-COGNITIVE | `run_architecture_benchmarks`, default seeds 42/101/202 + new 303–707 | The simple adaptive architecture B has the best task performance on both panels (+0.75, +0.77); the full OMNIS stack D (−0.20, −1.07) and the deep-RL variant E do not beat it. n = 3 and 5, wide CIs. | Complexity not supported |
| CausalTrace-Lab | default verified-calibration protocol (10 paired seeds) | Guarded − plain composer +2.41 [0.73, 3.99]; recombination conditions +5.9 and +11.9 | Supported (single default panel) |
| Causeway | policy study, 64 paired seeds, 4 model lenses | Policy package vs current practice: livelihood +1.4, basin +7.5, equity +5.5; the same direction under every lens | Analysis-instrument result |
| HYPERION-20 | 5-policy scheduler benchmark | All policies complete 9/9 jobs; adaptive policies ≈ 1.5 % faster than static at near-identical energy | No meaningful difference |
| Ecosim-Hivemind | `runExperiment` (4 replicates × 600 ticks), 3 seeds (seed must be a string) | Shared-hive population − baseline +1.3, +9.0, +10.5, each within ≈ 1 SE | Consistent direction, not significant |
| TESSERA | `cli/run-study.mjs` default | All arms ≈ 27 % in-domain and on unseen tasks | No arm difference |
| EcoSim | correct entry point `main.py`, seeds 7–9 | Runs (e.g. seed 7: 115 herbivores, 11 predators, 93.6 % resource capacity) | Descriptive |
| NEUROHIVE | native argparse CLI, seeds 42, 7, 11 | Self-replication factory simulation completes; per-unit task loads reported | Descriptive |
| Mnemorph | `tools/run-benchmark.js` (smoke config) | Completed; 120 auditor rows with frozen-prediction Brier scores | Executed (smoke config only) |

Reclassified from source: 13 pure visual/animation pages → training not applicable; 11 open-ended interactive sandboxes → deterministic tools; EnviroGen → deterministic tool. Ecosystem-Simulator-Experiment no longer exists on GitHub (HTTP 404).

**Still blocked (2):** supermix-archimedes (its held-out split needs `fly_run/experience.jsonl`, absent everywhere) and Race-ai (a turtle-graphics GUI that would open windows on the desktop).

**Infrastructure fix:** the worker's evidence sync now skips `*_repo/`, `*_state/` and `*_work/` scratch copies (it had re-uploaded a 599 MB checkpoint).

## SONAPSE-LATTICE (new repository, created 2026-11-30) and the last two blocked repositories

| Repository | Protocol | Result | Label |
|---|---|---|---|
| SONAPSE-LATTICE @ `97f802c` | `experiments/mechanisms.js` as shipped (seeds 1–5) | **Identical to the archived `research/mechanisms-*.json`** (timings excluded) | Exact reproduction |
| SONAPSE-LATTICE | `cli.js benchmark experiments/smoke.json` (seeds 1–5) | 30/30 records (metrics + state hashes) identical to the latest archived smoke run; the earlier archive matches 10/30 because it predates a source change | Exact reproduction |
| SONAPSE-LATTICE | same mechanism protocols on new seeds 6–25 (copy differing only in the seed list, hashed; repository untouched) | Graft reconstruction: the linear representation beats the spiking pulse code (MSE +0.038 [0.035, 0.041]) and the hybrid (+0.066 [0.062, 0.071]); pulse beats hybrid. **The learned planner is worse than the reactive agent** (reward −254 [−418, −117]; same arrival on 15/20). The regulated developmental network grows to 11 cells and spikes more (+22.6 [12.3, 33.2]). | Replicated (20 seeds) |
| SONAPSE-LATTICE | smoke benchmark on seeds 6–25 | XOR SGD reaches 100 % on 18/20 seeds (75 % on 2); +0.46 accuracy over the untrained network [0.39, 0.51] | Replicated |
| supermix-archimedes (workaround) | Its own dev split needs the missing `fly_run/experience.jsonl`. Instead: **600 provably held-out rows**, i.e. Expanse-v2 `fresh_{omni,code,math}` first committed 2026-09-24, after the final model was published on 2026-09-21; 0 exact overlaps with its training corpus. Graft ablation via the model's own `skip_grafts` / `use_fly` switches, paired per row. | Skipping all grafts raises held-out loss by **+0.0026 [0.0014, 0.0037]** (≈ 0.3 %); math +0.0041 [0.0022, 0.0062], code +0.0013 [0.0005, 0.0025], omni +0.0023 [−0.0007, +0.0050]. Fly core off: +0.0002 (no effect). Learned gate magnitudes are small (0.01–0.04). | Held-out; grafts give a tiny real gain, the fly core none |
| Race-ai (workaround) | Headless driver: a no-op `turtle` stand-in and a simulated clock (60 frames = 1 s, 900 frames per generation) make it run without windows and deterministically (verified by an identical rerun); game, network, selection and mutation code unmodified. Mutation 0.1 (default) vs 0.0, 5 seeds × 30 generations. | Mean best fitness over the last 5 generations: mutation − none = +4.4, +1.2, +2.3, 0.0, −0.8 (mean +1.4 [−0.09, +3.08]). Fitness stays at 1–15: bots almost never reach the first checkpoint (worth 1,000). | Not significant; the task is barely solved |

**No repository remains blocked.**
