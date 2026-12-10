"""Run the checker on every case in tests/cases/ and compare with the expected results.

    .venv/bin/python scripts/run_all.py            # print a table; writes nothing
    .venv/bin/python scripts/run_all.py --record   # also write one result file per case
                                                   # and results/SUMMARY.md (needs a clean tree)

No API key, network, or environment variables are needed.
"""
import datetime
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_case  # noqa: E402

ROOT = run_case.ROOT
CASES = sorted((ROOT / "tests" / "cases").glob("T*.yaml"), key=lambda p: int(re.sub(r"\D", "", p.stem)))


def fmt(t):
    verdict, step, rule = t
    if verdict == "fail":
        return f"fail at step {step} ({rule})"
    return verdict


def summary(rows, commit, now):
    counts = {}
    for r, _ in rows:
        key = r["label"].split(" (")[0]
        counts[key] = counts.get(key, 0) + 1
    lines = [
        f"# Results summary: rule-based checker, T1 to T{len(rows)}",
        "",
        f"- **Commit:** `{commit}` (every row below ran against this commit)",
        f"- **Run at:** {now.isoformat(timespec='seconds')}",
        "- **Command:** `python scripts/run_all.py --record` (runs `python -m orgo_checker <case>` for each case)",
        "- **Checks:** scope screens (keywords, then no-charge), then atom balance, charge balance, valence, unexpected radicals. All code; no AI or API.",
        f"- **Totals:** " + ", ".join(f"{k}: {v}" for k, v in sorted(counts.items())) + f" (of {len(rows)})",
        "",
        "MATCH = the checker returned the expected result. NOT CAUGHT = the expected result needs chemical "
        "reasoning that this version does not do (AC6/AC7 not built, AC8 partly covered). "
        "MISMATCH = the checker returned something else. BLOCKED = the check could not run. "
        "Earlier result files (including the BLOCKED runs of the removed AI check) are kept in this folder.",
        "",
        "| Case | What it tests | Source | Expected | Rule-based checker returned | Result | Result file |",
        "|---|---|---|---|---|---|---|",
    ]
    for r, path in rows:
        c = r["case"]
        acs = ", ".join(a for a in c["acceptance_criteria"] if a != "AC9")
        lines.append(
            f"| {c['id']} | {acs}: {c['name']} | {c['source']['status']} | {fmt(r['expected'])} | "
            f"{fmt(r['actual'])} | {r['label']} | [{path.name}]({path.name}) |"
        )
    lines.append("")
    return "\n".join(lines)


def main(argv):
    record = argv == ["--record"]
    if argv and not record:
        sys.exit("usage: run_all.py [--record]")
    commit = run_case.require_clean_tree() if record else None
    now = datetime.datetime.now().astimezone()

    rows = []
    for case_file in CASES:
        r = run_case.run(case_file.relative_to(ROOT))
        path = run_case.write_result(r, commit, now) if record else None
        rows.append((r, path))
        print(f"{r['case']['id']:>4}  expected: {fmt(r['expected']):<38} got: {fmt(r['actual']):<38} {r['label']}")

    if record:
        (ROOT / "results" / "SUMMARY.md").write_text(summary(rows, commit, now))
        print(f"\nWrote {len(rows)} result files and results/SUMMARY.md (commit {commit[:7]}).")
    bad = [r for r, _ in rows if r["label"].startswith("MISMATCH")]
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
