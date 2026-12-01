"""Campaign IV §1: historical-evidence completeness audit for the 174 relevant repositories.

For each repo, lists the remote default-branch tree (gh api) and classifies evidence-bearing files:
  papers (pdf/tex, paper/report/whitepaper .md), results (json/csv/jsonl/npz/log under result/run/eval/log/benchmark/
  experiment/output paths or with metric-like names), checkpoints (.pt .pth .ckpt .safetensors .onnx .bin .h5 .pkl .npz
  in checkpoint/model/weights paths), and HF model references in the README.
Compares against data/evidence/raw/github_kai9987kai_<repo>/ (archived as <hash>_<basename>).
Status: complete | incomplete_collection (remote evidence not archived) | no_historical_data (nothing exists remotely).
"""
import base64, csv, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(r"C:\Users\kai99\Desktop\kjk")
LEDGER = ROOT / "data/reports/campaign_iii/portfolio/REPOSITORY_EVIDENCE_COMPLETION.json"
RAW = ROOT / "data/evidence/raw"
OUT = ROOT / "data/reports/campaign_iv"

PAPER = re.compile(r"\.(pdf|tex)$|(^|/)(paper|report|whitepaper|preprint|findings|results?)[^/]*\.md$", re.I)
RESDIR = re.compile(r"(^|/)(results?|runs?|evals?|evaluation|logs?|benchmarks?|experiments?|outputs?|reports?|artifacts?|metrics)(/|$)", re.I)
RESNAME = re.compile(r"(result|metric|eval|benchmark|score|summary|history|log|report|comparison|ablation|leaderboard)", re.I)
DATAEXT = re.compile(r"\.(json|jsonl|csv|tsv|log|txt|npz)$", re.I)
CKPTEXT = re.compile(r"\.(pt|pth|ckpt|safetensors|onnx|h5|keras|gguf)$|(^|/)(checkpoints?|weights|models?)/.*\.(bin|pkl|npz|npy)$", re.I)
SKIP = re.compile(r"(^|/)(node_modules|\.git|venv|\.venv|site-packages|dist|build)/|package(-lock)?\.json$|tsconfig|\.eslintrc|manifest\.json$", re.I)
HF = re.compile(r"huggingface\.co/((?:datasets/|spaces/)?[\w.-]+/[\w.-]+)")


def gh(path):
    r = subprocess.run(["gh", "api", path], capture_output=True, text=True, encoding="utf-8")
    return json.loads(r.stdout) if r.returncode == 0 else None


def classify(p):
    if SKIP.search(p):
        return None
    if CKPTEXT.search(p):
        return "checkpoint"
    if PAPER.search(p):
        return "paper"
    if DATAEXT.search(p) and (RESDIR.search(p) or RESNAME.search(p.rsplit("/", 1)[-1])):
        return "result"
    return None


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = json.loads(LEDGER.read_text())
    report = []
    for i, r in enumerate(rows):
        name = r["repository"]
        tree = gh(f"repos/kai9987kai/{name}/git/trees/HEAD?recursive=1")
        if tree is None:
            report.append(dict(repository=name, status="remote_unreachable"))
            continue
        files = [(t["path"], t.get("size", 0)) for t in tree.get("tree", []) if t["type"] == "blob"]
        found = {"paper": [], "result": [], "checkpoint": []}
        for p, s in files:
            c = classify(p)
            if c:
                found[c].append((p, s))
        readme = gh(f"repos/kai9987kai/{name}/readme")
        hf = []
        if readme and readme.get("content"):
            hf = sorted(set(HF.findall(base64.b64decode(readme["content"]).decode("utf-8", "ignore"))))
        adir = RAW / f"github_kai9987kai_{name}"
        archived = {f.name.split("_", 1)[1] if "_" in f.name else f.name for f in adir.iterdir()} if adir.exists() else set()
        missing = {k: [p for p, _ in v if p.rsplit("/", 1)[-1] not in archived] for k, v in found.items() if k != "checkpoint"}
        # checkpoints are recorded by reference (path + size), not copied; papers/results must be archived.
        n_remote = sum(len(v) for v in found.values())
        n_missing = sum(len(v) for v in missing.values())
        if n_remote == 0 and not hf:
            status = "no_historical_data"
        elif n_missing == 0:
            status = "complete"
        else:
            status = "incomplete_collection"
        report.append(dict(repository=name, programme=r["programme"], status=status, campaign_iii_historical_status=r["historical_status"],
                           remote_papers=len(found["paper"]), remote_results=len(found["result"]), remote_checkpoints=len(found["checkpoint"]),
                           checkpoint_refs=[{"path": p, "bytes": s} for p, s in found["checkpoint"]], hf_references=hf,
                           archived_files=len(archived), missing_papers=missing["paper"], missing_results=missing["result"],
                           tree_truncated=bool(tree.get("truncated"))))
        print(f"{i+1}/{len(rows)} {name}: {status} (missing {n_missing})", flush=True)
    (OUT / "EVIDENCE_COMPLETENESS_AUDIT.json").write_text(json.dumps(report, indent=1))
    with open(OUT / "EVIDENCE_COMPLETENESS_AUDIT.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["repository", "status", "remote_papers", "remote_results", "remote_checkpoints", "hf_references", "archived_files", "missing_papers", "missing_results"])
        for x in report:
            w.writerow([x["repository"], x["status"], x.get("remote_papers"), x.get("remote_results"), x.get("remote_checkpoints"),
                        ";".join(x.get("hf_references", [])), x.get("archived_files"), len(x.get("missing_papers", [])), len(x.get("missing_results", []))])


if __name__ == "__main__":
    sys.exit(main())
