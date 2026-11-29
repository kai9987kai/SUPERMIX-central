"""Campaign III study P1: Poseidon AURA and CHIMERA vs the frozen Tidal core under scarcity stress.

One scarcity level per job; 32 new paired TidePool worlds; all arms share the same pinned core
(sha256 a053104a...), the same world seeds, 64-step horizon and the native `world.rollout` loop.
Primary: survival; secondary: return, core inference calls, wall time per episode.
World seeds 870000001.. are disjoint from every archived AURA/CHIMERA receipt (144000001.., 202000001..).
"""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

CORE_SHA = "a053104ae63dc7f86baa15b4b34e46730e1ccb92117f221801fb21f90d2d6c27"
PIN = "b92654eec10ed54598bc48e21394875e055aba38"


class CountingCore:
    def __init__(self, core):
        self._core, self.calls = core, 0

    def act(self, obs):
        self.calls += 1
        return self._core.act(obs)

    def __getattr__(self, name):
        return getattr(self._core, name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--poseidon", type=Path, required=True)
    ap.add_argument("--scarcity", type=float, required=True)
    ap.add_argument("--worlds", type=int, default=32)
    ap.add_argument("--first-seed", type=int, default=870000001)
    ap.add_argument("--output", type=Path, required=True)
    a = ap.parse_args()
    import subprocess
    rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=a.poseidon, text=True).strip()
    core_path = a.poseidon / "runs/tidal_dagger/core.pt"
    sha = hashlib.sha256(core_path.read_bytes()).hexdigest()
    if rev != PIN or sha != CORE_SHA:
        raise SystemExit(f"pin mismatch rev={rev} core={sha}")
    sys.path.insert(0, str(a.poseidon))
    import torch
    torch.set_num_threads(1)
    from poseidon.core import CoreRuntime
    from poseidon.aura import AuraController
    from poseidon.chimera import ChimeraController
    from poseidon.world import rollout

    base = CoreRuntime(core_path)
    rows = []
    seeds = list(range(a.first_seed, a.first_seed + a.worlds))
    for i, seed in enumerate(seeds):
        arms = ["core", "aura", "chimera"]
        if i % 2:
            arms.reverse()
        for arm in arms:
            core = CountingCore(base)
            ctrl = core if arm == "core" else (AuraController(core=core) if arm == "aura" else ChimeraController(core=core))
            if hasattr(ctrl, "reset") and arm != "core":
                ctrl.reset(scarcity=a.scarcity)
            t0 = time.perf_counter()
            ep = rollout(ctrl, seed=seed, max_steps=64, scarcity=a.scarcity, include_trajectory=False)
            rows.append(dict(seed=seed, arm=arm, scarcity=a.scarcity, steps=int(ep["steps"]), survived=bool(ep["survived"]),
                             reward=float(ep["reward"]), death_reason=ep.get("death_reason"), core_calls=core.calls,
                             seconds=time.perf_counter() - t0))
    after = hashlib.sha256(core_path.read_bytes()).hexdigest()
    out = dict(poseidon_revision=rev, core_sha256=sha, core_sha256_after=after, scarcity=a.scarcity, seeds=seeds, rows=rows)
    out["receipt_sha256"] = hashlib.sha256(json.dumps(out, sort_keys=True).encode()).hexdigest()
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(out, indent=2))
    print(json.dumps({"steps": sum(r["steps"] for r in rows), "native_counter": "tidepool_env_steps",
                      "environment_interactions": sum(r["steps"] for r in rows)}))


if __name__ == "__main__":
    main()
