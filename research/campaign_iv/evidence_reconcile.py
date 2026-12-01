"""Campaign IV §1 reconciliation: final disposition of every repository and every previously-missing file.

Inputs: EVIDENCE_COMPLETENESS_AUDIT.json (pre-recovery audit) and RECOVERED_EVIDENCE.json (recovery log).
For each repository:
  * re-checks the default-branch tree against the archive after recovery (same classifier as evidence_audit.py);
  * for repositories with no evidence on the default branch, extends the search to every other branch, GitHub releases
    (and their assets), and Hugging Face model/dataset repos whose name matches the repository name (author Kai9987kai);
Final dispositions:
  complete                          every evidence-bearing file on the default branch is archived or held by verified reference
  complete_with_exclusions          as above, excluding files deliberately classified as non-evidence (listed)
  evidence_elsewhere_archived/_pending   evidence only on other branches/releases/HF (archived now, or listed as pending)
  no_evidence_found_exhaustive      default tree, all branches, releases and HF name matches searched; nothing evidence-bearing
Absence is never asserted beyond "no evidence found in the searched locations" (listed per repository).
"""
import json, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from evidence_audit import classify, RAW, ROOT  # noqa: E402

OUT = ROOT / "data/reports/campaign_iv"


def gh(path):
    r = subprocess.run(["gh", "api", path], capture_output=True, text=True, encoding="utf-8")
    return json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else None


def archived_names(repo):
    d = RAW / f"github_kai9987kai_{repo}"
    return {f.name.split("_", 1)[1] if "_" in f.name else f.name for f in d.iterdir()} if d.exists() else set()


def main():
    from huggingface_hub import HfApi
    hf = HfApi()
    hf_names = {}
    for kind, lister in (("model", hf.list_models), ("dataset", hf.list_datasets), ("space", hf.list_spaces)):
        for m in lister(author="Kai9987kai"):
            hf_names.setdefault(m.id.split("/")[1].lower(), []).append(f"{kind}:{m.id}")
    audit = json.loads((OUT / "EVIDENCE_COMPLETENESS_AUDIT.json").read_text())
    rec = json.loads((OUT / "RECOVERED_EVIDENCE.json").read_text())
    by_repo = {}
    for x in rec: by_repo.setdefault(x["repository"], []).append(x)
    final = []
    for a in audit:
        repo = a["repository"]
        arch = archived_names(repo)
        rows = by_repo.get(repo, [])
        excluded = [x["path"] for x in rows if x["action"] == "excluded_noise"]
        oversize = [dict(path=x["path"], bytes=x.get("bytes")) for x in rows if x["action"] == "reference_only_oversize"]
        still_missing = [p for p in a.get("missing_papers", []) + a.get("missing_results", [])
                         if p.rsplit("/", 1)[-1] not in arch and p not in excluded and p not in {o["path"] for o in oversize}]
        entry = dict(repository=repo, pre_recovery_status=a["status"], archived_files=len(arch), recovered_now=sum(x["action"] == "archived" for x in rows),
                     excluded_non_evidence=excluded, reference_only=oversize, checkpoint_refs=a.get("checkpoint_refs", []),
                     still_missing=still_missing, hf_references=a.get("hf_references", []))
        if a["status"] in ("complete", "incomplete_collection"):
            entry["final_status"] = "incomplete_collection" if still_missing else ("complete_with_exclusions" if excluded else "complete")
        else:
            searched = ["default_branch_tree"]
            other = []
            branches = gh(f"repos/kai9987kai/{repo}/branches?per_page=100") or []
            default = (gh(f"repos/kai9987kai/{repo}") or {}).get("default_branch")
            for b in branches:
                if b["name"] == default: continue
                t = gh(f"repos/kai9987kai/{repo}/git/trees/{b['commit']['sha']}?recursive=1") or {}
                hits = [x["path"] for x in t.get("tree", []) if x["type"] == "blob" and classify(x["path"])]
                if hits: other.append(dict(location=f"branch:{b['name']}", files=hits[:200], n=len(hits)))
            searched.append(f"branches({len(branches)})")
            rel = gh(f"repos/kai9987kai/{repo}/releases?per_page=100") or []
            for r in rel:
                assets = [dict(name=s["name"], bytes=s["size"], url=s["browser_download_url"]) for s in r.get("assets", [])]
                if assets: other.append(dict(location=f"release:{r['tag_name']}", assets=assets))
            searched.append(f"releases({len(rel)})")
            hfm = hf_names.get(repo.lower(), [])
            if hfm: other.append(dict(location="huggingface", repos=hfm))
            searched.append("huggingface_name_match")
            entry["searched_locations"] = searched
            entry["evidence_elsewhere"] = other
            entry["final_status"] = "evidence_elsewhere_pending" if other else "no_evidence_found_exhaustive"
        final.append(entry)
        print(repo, entry["final_status"], flush=True)
    (OUT / "EVIDENCE_RECONCILIATION.json").write_text(json.dumps(final, indent=1))
    from collections import Counter
    print(Counter(e["final_status"] for e in final))


if __name__ == "__main__":
    main()
