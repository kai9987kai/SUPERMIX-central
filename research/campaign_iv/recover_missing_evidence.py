"""Campaign IV §1: fetch the papers/results the completeness audit found un-archived, into data/evidence/raw.

Excludes non-evidence noise: build/configure/compile logs, agent GUI logs, node/test state, and the two central
repositories' own Campaign III/IV outputs (those are NEXUS products, already archived on HF).
Files are fetched from the repo's default branch via the GitHub contents API (raw media type), stored as
<sha1(path)[:10]>_<basename>, and recorded with their sha256 and source path in RECOVERED_EVIDENCE.json.
Files over 25 MB are recorded by reference only.
"""
import hashlib, json, re, subprocess
from pathlib import Path

ROOT = Path(r"C:\Users\kai99\Desktop\kjk")
AUD = ROOT / "data/reports/campaign_iv/EVIDENCE_COMPLETENESS_AUDIT.json"
RAW = ROOT / "data/evidence/raw"
NOISE = re.compile(r"(build|configure|compile|cmake|npm|pip|install)[^/]*\.log$|\.codex|stderr|stdout|(^|/)(build-portable|node_modules|output/web-game)|"
                   r"(^|/)tests?/fixtures/", re.I)
CENTRAL = {"SONAPSE-central", "SUPERMIX-central"}
LIMIT = 25 * 2 ** 20


def main():
    aud = json.loads(AUD.read_text())
    log = []
    for r in aud:
        if r.get("status") != "incomplete_collection" or r["repository"] in CENTRAL:
            continue
        sizes = {}
        tree = json.loads(subprocess.run(["gh", "api", f"repos/kai9987kai/{r['repository']}/git/trees/HEAD?recursive=1"],
                                         capture_output=True, text=True, encoding="utf-8").stdout)
        sizes = {t["path"]: t.get("size", 0) for t in tree["tree"] if t["type"] == "blob"}
        for kind in ("missing_papers", "missing_results"):
            for p in r[kind]:
                if NOISE.search(p):
                    log.append(dict(repository=r["repository"], path=p, action="excluded_noise")); continue
                if sizes.get(p, 0) > LIMIT:
                    log.append(dict(repository=r["repository"], path=p, bytes=sizes[p], action="reference_only_oversize")); continue
                res = subprocess.run(["gh", "api", "-H", "Accept: application/vnd.github.raw", f"repos/kai9987kai/{r['repository']}/contents/{p}"],
                                     capture_output=True)
                if res.returncode:
                    log.append(dict(repository=r["repository"], path=p, action="fetch_failed", error=res.stderr.decode()[:200])); continue
                d = RAW / f"github_kai9987kai_{r['repository']}"; d.mkdir(parents=True, exist_ok=True)
                dst = d / f"{hashlib.sha1(p.encode()).hexdigest()[:10]}_{p.rsplit('/', 1)[-1]}"
                dst.write_bytes(res.stdout)
                log.append(dict(repository=r["repository"], path=p, kind=kind[8:-1], action="archived", file=str(dst.relative_to(ROOT)),
                                bytes=len(res.stdout), sha256=hashlib.sha256(res.stdout).hexdigest()))
    out = ROOT / "data/reports/campaign_iv/RECOVERED_EVIDENCE.json"
    out.write_text(json.dumps(log, indent=1))
    from collections import Counter
    print(Counter(x["action"] for x in log), sum(x.get("bytes", 0) for x in log if x["action"] == "archived") / 2 ** 20, "MB")


if __name__ == "__main__":
    main()
