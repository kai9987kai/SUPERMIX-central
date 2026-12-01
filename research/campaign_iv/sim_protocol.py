"""Campaign IV §5: uniform scientific protocol for deterministic browser simulators (no learning endpoint fabricated).

The page is loaded unmodified (file:// or local HTTP). An init script seeds Math.random (mulberry32) and Playwright's
virtual clock drives timers and requestAnimationFrame, so simulated time is decoupled from wall time.
Per simulator:
  reproducibility : seed A twice -> identical readout vector and canvas hashes at every checkpoint?
  sensitivity     : seed B vs seed A -> fraction of readouts that differ (stochastic vs deterministic dynamics)
  stability       : readouts at 10 s, 120 s, 600 s simulated; any NaN/Infinity text, console/page errors, frozen readouts
  efficiency      : wall seconds per simulated second (virtual clock fast-forward)
Readouts = every visible text node that parses as a finite/non-finite number (canvas pixels hashed separately).
"""
import argparse, hashlib, json, re, subprocess, time
from pathlib import Path

SEED_JS = """(() => { let s = %d >>> 0; Math.random = function () { s |= 0; s = s + 0x6D2B79F5 | 0;
  let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; })();"""
COLLECT = """() => { const nums = []; const bad = [];
  const w = document.createTreeWalker(document.body || document.documentElement, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) { const t = w.currentNode.textContent.trim(); if (!t || t.length > 80) continue;
    const el = w.currentNode.parentElement; if (!el || el.closest('script,style')) continue;
    if (/\\b(NaN|Infinity)\\b/.test(t)) bad.push(t);
    const m = t.match(/-?\\d+(\\.\\d+)?(e-?\\d+)?/g); if (m) for (const x of m) nums.push(Number(x)); }
  const canv = [...document.querySelectorAll('canvas')].slice(0, 4).map(c => { try { return c.toDataURL().length + ':' + c.toDataURL().slice(-64); } catch (e) { return 'tainted'; } });
  return {nums, bad, canv, n_canvas: document.querySelectorAll('canvas').length}; }"""
CHECKPOINTS = (10_000, 120_000, 600_000)


def run_once(page_url, seed, start_js):
    from playwright.sync_api import sync_playwright
    errors, snaps, started = [], [], []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1280, "height": 900})
        pg.on("pageerror", lambda e: errors.append(str(e)[:200]))
        pg.on("console", lambda m: errors.append(m.text[:200]) if m.type == "error" else None)
        pg.add_init_script(SEED_JS % seed)
        pg.clock.install(time=0)
        pg.goto(page_url); pg.clock.run_for(1500)
        auto = r"""() => { const b = [...document.querySelectorAll('button,[role=button],input[type=button]')].find(x =>
              /^\s*(start|run|play|begin|simulate|launch|go)\b/i.test(x.innerText || x.value || '') && x.offsetParent !== null);
              if (b) { b.click(); return (b.innerText || b.value).trim().slice(0, 40); } return null; }"""
        try: started.append(pg.evaluate(start_js) if start_js else pg.evaluate(auto))
        except Exception as e: errors.append("start: " + str(e)[:150])
        pg.clock.run_for(500)
        t_prev = 0
        for cp in CHECKPOINTS:
            w0 = time.perf_counter(); pg.clock.run_for(cp - t_prev); wall = time.perf_counter() - w0; t_prev = cp
            s = pg.evaluate(COLLECT); s.update(sim_ms=cp, wall_s=wall)
            s["screen"] = hashlib.sha256(pg.screenshot(animations="allow")).hexdigest()[:16]
            s["digest"] = hashlib.sha256(json.dumps([s["nums"], s["canv"]]).encode()).hexdigest()
            snaps.append(s)
        b.close()
    snaps[0]["started_with"] = started[0] if started else None
    return snaps, errors


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", type=Path, required=True); ap.add_argument("--html", required=True)
    ap.add_argument("--start-js", default="", help="optional: click the page's own start/run control")
    ap.add_argument("--output", type=Path, required=True)
    a = ap.parse_args()
    rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=a.repo, text=True).strip()
    page = (a.repo / a.html).resolve()
    url = page.as_uri()
    A1, eA1 = run_once(url, 1234, a.start_js); A2, eA2 = run_once(url, 1234, a.start_js); B, eB = run_once(url, 98765, a.start_js)
    res = []
    for i, cp in enumerate(CHECKPOINTS):
        na, nb = A1[i]["nums"], B[i]["nums"]
        diff = sum(1 for x, y in zip(na, nb) if x != y) / max(1, min(len(na), len(nb)))
        prev = A1[i - 1]["nums"] if i else None
        prev_screen = A1[i - 1]["screen"] if i else None
        res.append(dict(sim_s=cp / 1000, reproducible=A1[i]["digest"] == A2[i]["digest"], readouts=len(na),
                        seed_sensitivity_fraction=diff, nonfinite_readouts=A1[i]["bad"][:10],
                        frozen_since_previous=(prev == na) if prev is not None else None,
                        screen_changed_since_previous=(prev_screen != A1[i]["screen"]) if prev_screen else None,
                        screen_reproducible=A1[i]["screen"] == A2[i]["screen"], screen_seed_sensitive=A1[i]["screen"] != B[i]["screen"],
                        wall_s=A1[i]["wall_s"], wall_per_sim_s=A1[i]["wall_s"] / ((cp - (CHECKPOINTS[i - 1] if i else 0)) / 1000)))
    out = dict(repo=a.repo.name, revision=rev, html=a.html, html_sha256=hashlib.sha256(page.read_bytes()).hexdigest(),
               start_js=a.start_js, checkpoints=res, errors=dict(seedA_run1=eA1[:20], seedA_run2=eA2[:20], seedB=eB[:20]),
               n_canvas=A1[0]["n_canvas"], started_with=A1[0].get("started_with"),
               verdict=dict(reproducible_all=all(r["reproducible"] for r in res), any_nonfinite=any(r["nonfinite_readouts"] for r in res),
                            page_errors=len(eA1), stochastic=any(r["seed_sensitivity_fraction"] > 0 for r in res),
                            dynamics_active=any(r["frozen_since_previous"] is False or r["screen_changed_since_previous"] for r in res),
                            screen_reproducible_all=all(r["screen_reproducible"] for r in res)))
    a.output.parent.mkdir(parents=True, exist_ok=True); a.output.write_text(json.dumps(out, indent=1))
    print(json.dumps(out["verdict"]))


if __name__ == "__main__":
    main()
