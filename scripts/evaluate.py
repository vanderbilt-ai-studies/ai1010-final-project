"""Evaluation run for SPEC.md "Evaluation" (criteria E1-E10, issue #5).

    .venv/bin/python scripts/evaluate.py            # print the criterion table; writes nothing
    .venv/bin/python scripts/evaluate.py --record   # also write results/EVALUATION.md and the raw JSON
                                                    # (needs a clean tree, so the commit is exact)

For every case in tests/cases/ it:
- runs the real checker twice as a user would (`python -m orgo_checker <case>`), timing each run (E7, E8);
- runs two baselines on the same cases (E10, and the "misleading score" check):
    answer-key: the same rules, but only starting mixture vs the final step (what a student
                can do today by comparing their final answer with the key; it cannot see steps);
    always-pass: approves everything;
- checks every failure message for answer leaks (E5) and for naming the step and rule (E6).
E9 (fresh clone) is recorded separately; E6's "clear to a student" part needs a person.
"""
import datetime
import json
import re
import subprocess
import sys
import time
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import run_case  # noqa: E402
from orgo_checker.__main__ import student_input  # noqa: E402
from orgo_checker.deterministic import check_mechanism  # noqa: E402

CASES = sorted((ROOT / "tests" / "cases").glob("T*.yaml"), key=lambda p: int(re.sub(r"\D", "", p.stem)))
RULE_WORDS = {"atom_balance": "Atoms", "charge_balance": "Charge", "valence": "valence", "radical": "unpaired"}
SPEED_LIMIT_S = 2.0


# Set by hand after Raphael reads the hints (E6 person part is not measured by this script).
E6_PERSON_STATUS = "PASS: all 8 accepted (T4 and T21 re-read after #9 on 2026-12-10)"


def latest_fresh_clone():
    """Newest fresh-clone record (E9 is run by hand, not by this script)."""
    files = sorted((ROOT / "results").glob("*_fresh_clone*.md"), key=lambda p: p.stat().st_mtime)
    return files[-1].name if files else "(none)"


def run_checker(rel):
    t0 = time.perf_counter()
    proc = subprocess.run([sys.executable, "-m", "orgo_checker", rel], cwd=ROOT, capture_output=True, text=True)
    return proc, time.perf_counter() - t0


def triple(report):
    return (report["verdict"], report["first_failing_step"] or "none", report["rule_broken"] or "none")


def answer_key_baseline(student):
    """Compare only the starting mixture with the final species. It cannot point to a step:
    if the final answer is wrong it can only say 'your final answer' (= the last step)."""
    last = student["steps"][-1]
    r = check_mechanism(student["initial_species"], [{"n": last["n"], "species": last["species"]}])
    return triple(r)


def leaks(case, report):
    """E5: does a failure message contain species from later steps or the reference mechanism?"""
    if report["verdict"] != "fail":
        return []
    msg = report["message"] or ""
    step = report["first_failing_step"]
    shown = set()
    for s in case["steps"]:
        if s["n"] <= step:
            shown.update(s["species"].split("."))
    shown.update(case["initial_species"].split("."))
    found = []
    for s in case["steps"]:
        if s["n"] > step:
            for frag in s["species"].split("."):
                if len(frag) >= 4 and frag not in shown and frag in msg:
                    found.append(frag)
    ref = case.get("reference_mechanism", "")
    if ref and ref in msg:
        found.append("reference_mechanism text")
    return found


def names_step_and_rule(report):
    """E6 (code part): message names the step number and the rule in plain words."""
    if report["verdict"] != "fail":
        return None
    msg = report["message"] or ""
    return f"step {report['first_failing_step']}" in msg and RULE_WORDS[report["rule_broken"]] in msg


def main(argv):
    record = argv == ["--record"]
    if argv and not record:
        sys.exit("usage: evaluate.py [--record]")
    commit = run_case.require_clean_tree() if record else run_case.git("rev-parse", "HEAD")
    now = datetime.datetime.now().astimezone()

    rows, raw = [], {}
    for path in CASES:
        rel = path.relative_to(ROOT).as_posix()
        case = yaml.safe_load(path.read_text())
        (p1, t1), (p2, t2) = run_checker(rel), run_checker(rel)
        rep = json.loads(p1.stdout)
        expected = run_case.expected_of(case)
        actual = triple(rep)
        rows.append({
            "id": case["id"], "case": case, "expected": expected, "actual": actual,
            "label": run_case.label(expected, actual),
            "identical": p1.stdout == p2.stdout and p1.returncode == p2.returncode == 0,
            "times": (t1, t2),
            "answer_key": answer_key_baseline(student_input(case)),
            "always_pass": ("pass", "none", "none"),
            "leaks": leaks(case, rep),
            "names_step_and_rule": names_step_and_rule(rep),
        })
        raw[case["id"]] = {"run1": p1.stdout, "run2": p2.stdout, "seconds": [t1, t2],
                           "answer_key_baseline": list(rows[-1]["answer_key"])}

    def ids(pred):
        return [r["id"] for r in rows if pred(r)]

    def in_set(names):
        return lambda r: r["id"] in names

    E1 = {"T1", "T2", "T3", "T4", "T5", "T20", "T21", "T22"}
    E2 = {"T6", "T7", "T8", "T9", "T10", "T11", "T12", "T14"}
    E3 = {"T17", "T18", "T19"}
    E4 = {"T13", "T15", "T16"}
    match = lambda r: r["actual"] == r["expected"]  # noqa: E731
    fails = [r for r in rows if r["actual"][0] == "fail"]
    slowest = max(max(r["times"]) for r in rows)
    ak_ok = ids(lambda r: r["id"] in E1 and r["answer_key"] == r["expected"])
    ck_ok = ids(lambda r: r["id"] in E1 and match(r))
    ak_missed = ids(lambda r: r["id"] in E1 and r["answer_key"][0] == "pass")

    def frac(ok, total):
        return f"{len(ok)}/{len(total)}"

    criteria = [
        ("E1", "Locates the first rule-breaking step", "100% of T1–T5, T20–T22 at exact step and rule",
         frac(ids(lambda r: r["id"] in E1 and match(r)), E1), len(ck_ok) == len(E1)),
        ("E2", "No false alarms on correct mechanisms", "0 false alarms on T6–T12, T14",
         f"{len(ids(lambda r: r['id'] in E2 and r['actual'][0] != 'pass'))} false alarms of {len(E2)}",
         all(r["actual"][0] == "pass" for r in rows if r["id"] in E2)),
        ("E3", "Unsure on out-of-scope chemistry", "100% of T17, T18, T19 return unsure",
         frac(ids(lambda r: r["id"] in E3 and r["actual"][0] == "unsure"), E3),
         all(r["actual"][0] == "unsure" for r in rows if r["id"] in E3)),
        ("E4", "Catches balanced-but-wrong chemistry (not built)", "100% of T13, T15, T16 at expected step",
         frac(ids(lambda r: r["id"] in E4 and match(r)), E4), all(match(r) for r in rows if r["id"] in E4)),
        ("E5", "Hint does not give away the answer", "no failure message leaks later species or the reference",
         f"{sum(1 for r in fails if r['leaks'])} leaks in {len(fails)} failure messages",
         not any(r["leaks"] for r in fails)),
        ("E6", "Hint names step and rule (code part)", "every failure message names step and rule",
         f"{sum(1 for r in fails if r['names_step_and_rule'])}/{len(fails)} failure messages",
         all(r["names_step_and_rule"] for r in fails)),
        ("E7", "Same input, same verdict", "100% identical output over 2 runs",
         f"{sum(r['identical'] for r in rows)}/{len(rows)} identical", all(r["identical"] for r in rows)),
        ("E8", "Fast enough", f"every case < {SPEED_LIMIT_S:.0f} s", f"slowest run {slowest:.2f} s",
         slowest < SPEED_LIMIT_S),
        ("E10", "Adds value over the answer-key baseline",
         "locates more of T1–T5, T20–T22 than the baseline, and the baseline misses intermediate-step errors",
         f"checker {len(ck_ok)}/{len(E1)} vs answer-key {len(ak_ok)}/{len(E1)}; answer-key passes {', '.join(ak_missed) or 'none'}",
         len(ck_ok) > len(ak_ok) and bool(ak_missed)),
    ]
    totals = {
        "checker": sum(match(r) for r in rows),
        "answer_key": sum(r["answer_key"] == r["expected"] for r in rows),
        "always_pass": sum(r["always_pass"] == r["expected"] for r in rows),
    }

    for c in criteria:
        print(f"{c[0]:<4} {'PASS' if c[4] else 'FAIL'}  {c[1]}: {c[3]}")
    print(f"Whole-suite matches: checker {totals['checker']}/{len(rows)}, answer-key baseline {totals['answer_key']}/{len(rows)}, "
          f"always-pass baseline {totals['always_pass']}/{len(rows)}")

    if not record:
        return 0

    def fmt(t):
        return f"fail at step {t[1]} ({t[2]})" if t[0] == "fail" else t[0]

    stamp = f"{now:%Y-%m-%d}"
    raw_name = f"{stamp}_evaluation_raw.json"
    (ROOT / "results" / raw_name).write_text(json.dumps({"commit": commit, "run_at": now.isoformat(), "cases": raw}, indent=2))
    lines = [
        "# Evaluation run (SPEC.md criteria E1–E10, issue #5)",
        "",
        f"- **Commit:** `{commit}`",
        f"- **Run at:** {now.isoformat(timespec='seconds')}",
        "- **Command:** `python scripts/evaluate.py --record`",
        "- **Standards:** committed in SPEC.md before this run (commit 8c18b95).",
        f"- **Raw output:** [`{raw_name}`]({raw_name}) (both checker runs per case, timings, and baseline verdicts)",
        "",
        "## Criteria",
        "",
        "| ID | Criterion | Standard | Result | Meets standard |",
        "|---|---|---|---|---|",
    ]
    lines += [f"| {c[0]} | {c[1]} | {c[2]} | {c[3]} | {'PASS' if c[4] else '**FAIL**'} |" for c in criteria]
    lines += [
        # The person part is not measured by this script. It was done by hand on 2026-12-01 (issue #6),
        # so a re-run points to that record instead of resetting the row to pending.
        "| E6 (person part) | Hint is clear to a student | Raphael reads each failure message | done by hand, "
        "outside this script. 2026-12-01: T1, T2, T3, T5 accepted; T4 reworded "
        "([#6](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/6)). 2026-12-10: T20, T22 "
        "accepted; T21 (and T4, same message) reworded to drop SMILES "
        "([#9](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/9), "
        "[`docs/hint_review_T20-T22.md`](../docs/hint_review_T20-T22.md)). "
        "Re-read if any hint wording changes | " + E6_PERSON_STATUS + " |",
        "| E9 | No cost or account | $0; fresh clone runs with README commands, no keys | see `"
        f"{latest_fresh_clone()}` (run by hand from a fresh clone; that file records the result) | "
        "PASS (fresh-clone run, not re-run here) |",
        "",
        "## Comparison with the baselines, every case",
        "",
        f"Whole-suite matches: **checker {totals['checker']}/{len(rows)}**, answer-key baseline {totals['answer_key']}/{len(rows)}, "
        f"always-pass baseline {totals['always_pass']}/{len(rows)}.",
        "",
        "| Case | Expected | Checker | Answer-key baseline | Always-pass | Checker runs identical | Slowest run (s) |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append(f"| {r['id']} | {fmt(r['expected'])} | {fmt(r['actual'])} ({r['label']}) | {fmt(r['answer_key'])} | "
                     f"pass | {'yes' if r['identical'] else 'NO'} | {max(r['times']):.2f} |")
    lines.append("")
    (ROOT / "results" / "EVALUATION.md").write_text("\n".join(lines))
    print(f"Wrote results/EVALUATION.md and results/{raw_name} (commit {commit[:7]}).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
