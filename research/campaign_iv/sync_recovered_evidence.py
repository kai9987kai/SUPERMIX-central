"""Campaign IV: push every newly recovered historical file to its programme archive on Hugging Face and verify by hash.

sonapse -> Kai9987kai/SONAPSE-EVIDENCE, supermix -> Kai9987kai/SUPERMIX-EVIDENCE, shared/unrelated -> NEXUS-CROSSRESEARCH,
path historical/raw/<repository>/<archived name>. Papers (.pdf/.tex/.md classified as paper) are additionally copied to
Kai9987kai/NEXUS-RESEARCH-PAPERS under <programme>/<repository>/. Verification: LFS sha256 or git-blob sha1 vs local bytes.
"""
import hashlib, json
from collections import defaultdict
from pathlib import Path
from huggingface_hub import CommitOperationAdd, HfApi

ROOT = Path(r"C:\Users\kai99\Desktop\kjk")
REP = ROOT / "data/reports/campaign_iv"
DEST = {"sonapse": "Kai9987kai/SONAPSE-EVIDENCE", "supermix": "Kai9987kai/SUPERMIX-EVIDENCE"}
PAPERS = "Kai9987kai/NEXUS-RESEARCH-PAPERS"


def blob_sha1(b):
    return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()


def main():
    api = HfApi()
    prog = {x["repository"]: x["programme"] for x in json.loads((ROOT / "data/reports/campaign_iii/portfolio/REPOSITORY_EVIDENCE_COMPLETION.json").read_text())}
    rec = [x for x in json.loads((REP / "RECOVERED_EVIDENCE.json").read_text()) if x["action"] == "archived"]
    for e in json.loads((REP / "EVIDENCE_RECONCILIATION.json").read_text()):
        for o in e["reference_only"]:
            if o.get("archived"):
                rec.append(dict(repository=e["repository"], file=str(Path(o["archived"]).relative_to(ROOT)) if Path(o["archived"]).is_absolute() else o["archived"], kind="result"))
    ops = defaultdict(list)
    for x in rec:
        local = ROOT / x["file"]
        target = DEST.get(prog[x["repository"]], "Kai9987kai/NEXUS-CROSSRESEARCH")
        path = f"historical/raw/{x['repository']}/{local.name}"
        ops[target].append((path, local))
        if x.get("kind") == "paper":
            ops[PAPERS].append((f"{prog[x['repository']]}/{x['repository']}/{local.name}", local))
    report = {}
    for repo_id, files in ops.items():
        import time
        for i in range(0, len(files), 15):
            chunk = files[i:i + 15]
            for attempt in range(5):
                try:
                    api.create_commit(repo_id=repo_id, repo_type="dataset", commit_message="Campaign IV: recovered historical evidence",
                                      operations=[CommitOperationAdd(path_in_repo=p, path_or_fileobj=str(l)) for p, l in chunk])
                    break
                except Exception as err:  # transient LFS-pointer race on the Hub: retry the same chunk
                    print("retry", repo_id, i, attempt, str(err)[:80], flush=True); time.sleep(20 * (attempt + 1))
            else:
                raise RuntimeError(f"commit failed after retries: {repo_id} chunk {i}")
        info = {f.path: f for f in api.list_repo_tree(repo_id, repo_type="dataset", path_in_repo="", recursive=True) if hasattr(f, "blob_id")}
        ok, bad = 0, []
        for p, l in files:
            b = l.read_bytes(); f = info.get(p)
            good = f is not None and ((f.lfs and f.lfs.sha256 == hashlib.sha256(b).hexdigest()) or (not f.lfs and f.blob_id == blob_sha1(b)))
            ok += good
            if not good: bad.append(p)
        report[repo_id] = dict(files=len(files), verified=ok, mismatched=bad)
        print(repo_id, len(files), ok, len(bad), flush=True)
    (REP / "RECOVERED_EVIDENCE_HF_INTEGRITY.json").write_text(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
