# SUPERMIX breadth studies — Campaign III (2026-11-29)

Pinned original repositories, native entrypoints and fixed endpoints. Raw outputs are in `campaign_iii/supermix/`, and the paired statistics in `supermix_effects.json`.

## 1. Supermix model lineage on a fresh held-out panel

Native scorer `source/eval_problem_solving.py` (Supermix @ `09fbca9`, clean tree). Each checkpoint was SHA-256 recorded. Every model saw the same 210 novel problems from **seed 4242** (207 unique). The archived comparisons used seed 65, which was also used to select fixes, so this panel is the first selection-free test. Tests are exact paired McNemar tests.

| Model | Accuracy | Paired contrast | Δ | p |
|---|---|---|---|---|
| v80 | 0.329 | | | |
| v86 | 0.382 | | | |
| v87 | 0.580 | v87 − v86 | **+0.198** | < 0.0001 |
| v88 | 0.667 | v88 − v87 | **+0.087** | 0.0003 |
| v89 | 0.705 | v89 − v88 | +0.039 | 0.057 |
| v91 control | 0.710 | − v89 | +0.005 | 1.0 |
| v91 rewired connectome | 0.710 | − control | 0.000 | 1.0 |
| v91 real connectome | 0.720 | − rewired | +0.010 | 0.63 |
| v93 neurogenesis | **0.889** | − v89 | **+0.184** | < 0.0001 |
| v100 scf balanced | 0.884 | − v93 | −0.005 | 1.0 |
| v103 scf synthesis | 0.879 | − v100 | −0.005 | 1.0 |

**Findings.**

- **Validated:** the archived v86 → v87 → v88 gains replicate on a selection-free panel, and v93 added +18 points over v89.
- **Validated:** releases v96–v103 added nothing measurable on this benchmark. Three successive releases are within ±0.5 points of v93.
- **Replicated negative:** real male-CNS wiring was no better than rewired wiring or no connectome at v91.

Limit: this is one benchmark family (quantitative word problems). The later releases may target abilities it does not measure.

## 2. Supermix-Expanse-v2 — locked replication R-CNS-006

`R-CNS-006` is H-CNS-006 copied byte-for-byte except for its id, notes and new seeds 11–13. It was locked with the lab's own `prereg.py lock` before any run. Every run used the unmodified `run_lab.py`, the frozen v3 trunk (SHA-256 `e3acba03…`, matching the historical locked runs), and 250 native steps per arm.

| Seed | Real wiring | Shuffled | Δ (real − shuffled) | Relative |
|---|---|---|---|---|
| 11 | 0.41938 | 0.41978 | −0.00041 | −0.10 % |
| 12 | 0.41919 | 0.41977 | −0.00058 | −0.14 % |
| 13 | 0.42040 | 0.42079 | −0.00039 | −0.09 % |

The preregistered rule needs all three seeds negative **and** a mean relative change of −0.25 % or better. Mean: −0.11 %. **Verdict: NOT SUPPORTED**, matching the archived verdict. The direction is consistent across seeds (real wiring is slightly better every time), but the effect is less than half the prespecified minimum. Across both architectures, connectome topology contributes at most a negligible benefit.

## 3. SUPERMIX-ANTIPODE — fresh-state replication of the preregistered primary

`scripts/run_primary.py --no-resume` on the committed preregistration (SHA-256 identical). Archived checkpoints and results were excluded, so the warm-up and all 9 arms retrained from scratch. 5 seeds, sealed test, Holm-adjusted.

- 7 of 9 paired contrasts and the warm-up test accuracy (0.316) reproduce **exactly**. Training is deterministic from source.
- The 2 G8 contrasts (AI-assisted arm) moved by 0.004, because its external review files were excluded from the fresh copy.
- **Every failure-guided arm is at or below ordinary positive fine-tuning:** negative curriculum −0.033, auto-verifier −0.037, contrastive negatives −0.013, steering distillation −0.020. **None survives Holm correction** (all p_holm = 1.0). Failure-guided learning is not supported in this architecture.

## 4. Not run — documented blockers

| Repository | Blocker | What would unblock it |
|---|---|---|
| supermix-archimedes | `fly_run/experience.jsonl` (FlyCore experience log) is in neither GitHub, the HF model repo nor any local copy. Without it the trainer's held-out split (seed 2026) cannot be rebuilt, and a substitute set could overlap training data. Final model downloaded and hashed (`4d65bf77…`). | Publish the experience log, or prespecify a fresh text-only evaluation set disjoint from training. |
| Supermix-expanse (v1) | Not attempted this window (compute budget). v1 checkpoint is 599 MB on HF. | Run `eval_expanse.py` v1 vs v3 on a fresh panel. |
