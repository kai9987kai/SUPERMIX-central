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
