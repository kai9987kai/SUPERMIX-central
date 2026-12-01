"""Campaign V: independent SUPERMIX evaluation, Levels A-E. Two modes.

  build  : generate the frozen sets once -> research/campaign_iv/supermix_eval_sets/level_{A..E}.jsonl + FREEZE.json
           (sha256 of every file and of this generator source). Refuses to overwrite an existing freeze.
  score  : score one checkpoint on the frozen sets with the native `eval_problem_solving.evaluate` (same scorer,
           extract_answer / is_correct, default max_new_tokens) -> per-level and per-family accuracy, replies.

Levels (none of B-E is produced by any Supermix training generator; A deliberately is):
  A  familiar generators, new examples: the native generate_novel over all 41 tasks, master seed 777001 (never used)
  B  familiar families, unseen PARAMETER RANGES/combinations: 4-digit add/sub, 2x2-digit multiplication, uncommon
     percentages (7, 35, 45 %), 7-8 value means, negative/large algebra, decreasing sequences, larger divisions
  C  UNSEEN GENERATORS for familiar operations: new phrasings / formats of the same arithmetic ("Add A and B.",
     "Compute the product of", "If x - b = c, what is x?", "Find P percent of N", "Calculate the mean of")
  D  UNSEEN TASK FAMILIES: remainder (a mod b), max/min of a list, square of n, digit sum, minutes->seconds,
     count of multiples, absolute difference
  E  COMPOSITIONAL / OOD: two learned skills chained ("mean of ... then add k", "solve x + b = c then multiply x by k",
     "P % of (a + b)", "next term of the sequence times k", "product of a and b minus c")
Every problem has a numeric answer so the native extractor applies unchanged.
"""
import argparse, hashlib, json, random, sys
from pathlib import Path

ROOT = Path(r"C:\Users\kai99\Desktop\kjk")
SETS = ROOT / "SUPERMIX-central/research/campaign_iv/supermix_eval_sets"
SUPERMIX = Path(r"C:\Users\kai99\Desktop\New folder (9)\Supermix")
N_PER_FAMILY = 20


def lvl_B(r):
    out = []
    for _ in range(N_PER_FAMILY):
        a, b = r.randint(1000, 9999), r.randint(1000, 9999); op = r.choice("+-")
        out.append(("B_arith_4digit", f"Solve this basic math problem: {a} {op} {b}", a + b if op == "+" else a - b))
        a, b = r.randint(11, 99), r.randint(11, 99)
        out.append(("B_mult_2x2", f"Solve this basic math problem: {a} x {b}", a * b))
        p, n = r.choice([7, 35, 45]), r.choice(range(20, 2001, 20))
        out.append(("B_percent_uncommon", f"What is {p}% of {n}?", p * n / 100))
        v = [r.randint(5, 99) for _ in range(r.choice([7, 8]))]
        out.append(("B_mean_long", f"Find the average (mean) of these numbers: {', '.join(map(str, v))}", sum(v) / len(v)))
        x, b = r.randint(-500, 500), r.randint(-500, 500)
        out.append(("B_algebra_large", f"Solve for x: x + {b} = {x + b}", x))
        s, st = r.randint(60, 200), r.randint(2, 12)
        t = [s - st * i for i in range(4)]
        out.append(("B_sequence_decreasing", f"What comes next in the sequence: {', '.join(map(str, t))}?", t[-1] - st))
    return out


def lvl_C(r):
    out = []
    for _ in range(N_PER_FAMILY):
        a, b = r.randint(100, 999), r.randint(10, 999)
        out.append(("C_add_phrased", f"Add {a} and {b}.", a + b))
        a, b = r.randint(11, 99), r.randint(2, 9)
        out.append(("C_product_phrased", f"Compute the product of {a} and {b}.", a * b))
        x, b = r.randint(-30, 30), r.randint(1, 30)
        out.append(("C_algebra_minus", f"If x - {b} = {x - b}, what is x?", x))
        p, n = r.choice([5, 10, 15, 20, 25]), r.randint(20, 2000)
        out.append(("C_percent_phrased", f"Find {p} percent of {n}.", p * n / 100))
        v = [r.randint(5, 99) for _ in range(r.choice([4, 5, 6]))]
        out.append(("C_mean_phrased", f"Calculate the mean of {', '.join(map(str, v))}.", sum(v) / len(v)))
        q, d = r.randint(11, 60), r.randint(2, 9)
        out.append(("C_divide_phrased", f"How many times does {d} go into {q * d}?", q))
    return out


def lvl_D(r):
    out = []
    for _ in range(N_PER_FAMILY):
        a, b = r.randint(20, 500), r.randint(3, 19)
        out.append(("D_remainder", f"What is the remainder when {a} is divided by {b}?", a % b))
        v = [r.randint(1, 999) for _ in range(5)]
        out.append(("D_max_of_list", f"What is the largest number in this list: {', '.join(map(str, v))}?", max(v)))
        out.append(("D_min_of_list", f"What is the smallest number in this list: {', '.join(map(str, v))}?", min(v)))
        n = r.randint(11, 60)
        out.append(("D_square", f"What is {n} squared?", n * n))
        n = r.randint(1000, 99999)
        out.append(("D_digit_sum", f"What is the sum of the digits of {n}?", sum(map(int, str(n)))))
        m = r.randint(2, 90)
        out.append(("D_minutes_to_seconds", f"How many seconds are in {m} minutes?", m * 60))
        a, b = r.randint(100, 999), r.randint(100, 999)
        out.append(("D_abs_difference", f"What is the distance between {a} and {b} on the number line?", abs(a - b)))
    return out


def lvl_E(r):
    out = []
    for _ in range(N_PER_FAMILY):
        v = [r.randint(5, 99) for _ in range(4)]; k = r.randint(5, 50)
        out.append(("E_mean_then_add", f"Find the average (mean) of these numbers: {', '.join(map(str, v))}, then add {k}.", sum(v) / 4 + k))
        x, b, k = r.randint(-20, 20), r.randint(-20, 20), r.randint(2, 9)
        out.append(("E_solve_then_multiply", f"Solve for x: x + {b} = {x + b}, then multiply x by {k}.", x * k))
        a, b, p = r.randint(10, 400), r.randint(10, 400), r.choice([10, 20, 25, 50])
        out.append(("E_percent_of_sum", f"What is {p}% of the sum of {a} and {b}?", p * (a + b) / 100))
        s, st, k = r.randint(3, 40), r.randint(2, 12), r.randint(2, 5)
        t = [s + st * i for i in range(4)]
        out.append(("E_next_term_times", f"What comes next in the sequence: {', '.join(map(str, t))}? Multiply that term by {k}.", (t[-1] + st) * k))
        a, b, c = r.randint(11, 99), r.randint(2, 9), r.randint(5, 60)
        out.append(("E_product_minus", f"Multiply {a} by {b} and then subtract {c}.", a * b - c))
    return out


def build():
    if (SETS / "FREEZE.json").exists():
        raise SystemExit("sets already frozen; refusing to overwrite")
    sys.path.insert(0, str(SUPERMIX / "source"))
    import eval_problem_solving as E
    SETS.mkdir(parents=True, exist_ok=True)
    levels = {"A": [(p.task, p.prompt, p.answer) for p in E.generate_novel(205, seed=777001, tasks=E.expand_task_set("all"))]}
    for name, fn, seed in (("B", lvl_B, 880001), ("C", lvl_C, 880002), ("D", lvl_D, 880003), ("E", lvl_E, 880004)):
        levels[name] = fn(random.Random(seed))
    freeze = {"generator_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), "supermix_revision": E.__file__, "files": {}}
    for k, rows in levels.items():
        f = SETS / f"level_{k}.jsonl"
        f.write_text("".join(json.dumps(dict(level=k, task=t, prompt=p, answer=float(a))) + "\n" for t, p, a in rows), encoding="utf-8")
        freeze["files"][f.name] = dict(n=len(rows), sha256=hashlib.sha256(f.read_bytes()).hexdigest())
    (SETS / "FREEZE.json").write_text(json.dumps(freeze, indent=1)); print(json.dumps(freeze["files"]))


def score(checkpoint, label, out):
    freeze = json.loads((SETS / "FREEZE.json").read_text())
    for name, meta in freeze["files"].items():
        if hashlib.sha256((SETS / name).read_bytes()).hexdigest() != meta["sha256"]: raise SystemExit(f"{name} changed since freeze")
    sys.path.insert(0, str(SUPERMIX / "source"))
    import os; os.chdir(SUPERMIX)
    import eval_problem_solving as E, torch
    torch.set_num_threads(8)
    res = {"label": label, "checkpoint": str(checkpoint), "checkpoint_sha256": hashlib.sha256(Path(checkpoint).read_bytes()).hexdigest(), "levels": {}}
    rows_all = []
    for name in sorted(freeze["files"]):
        rows = [json.loads(l) for l in open(SETS / name, encoding="utf-8")]
        probs = [E.Problem(r["task"], r["prompt"], r["answer"], "novel") for r in rows]
        tr = []; rep = E.evaluate(Path(checkpoint), probs, transcript=tr)
        corr = [bool(t.get("correct")) for t in tr]
        fam = {}
        for r, c in zip(rows, corr): fam.setdefault(r["task"], []).append(c)
        res["levels"][name[6]] = dict(n=len(rows), accuracy=sum(corr) / len(corr), per_family={k: sum(v) / len(v) for k, v in fam.items()})
        rows_all += [dict(level=name[6], task=r["task"], prompt=r["prompt"], answer=r["answer"], reply=t.get("reply"), predicted=t.get("predicted"), correct=c)
                     for r, t, c in zip(rows, tr, corr)]
    out.parent.mkdir(parents=True, exist_ok=True); out.write_text(json.dumps(res, indent=1))
    out.with_suffix(".replies.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows_all), encoding="utf-8")
    print(json.dumps({"steps": 0, "native_counter": "evaluation_only", "environment_interactions": len(rows_all)}))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("mode", choices=["build", "score"])
    ap.add_argument("--checkpoint"); ap.add_argument("--label"); ap.add_argument("--output", type=Path)
    a = ap.parse_args()
    build() if a.mode == "build" else score(a.checkpoint, a.label, a.output)
