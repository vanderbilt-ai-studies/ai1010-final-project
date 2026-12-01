"""Run the checker on one case and write a result file to results/.

    .venv/bin/python scripts/run_case.py tests/cases/T1.yaml

The result file records: the input case (path and its contents), the commit the
run used, the exact command, the raw checker output, and the expected verdict
from the case file next to the actual one. Refuses to run on a dirty working
tree, so the recorded commit is exactly the code and case that ran. Never
overwrites an earlier result file.
"""
import datetime
import json
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent

# Expected rules that need chemical reasoning, which this rule-based version does not do (SPEC.md).
REASONING_RULES = {
    "missed_rearrangement", "reversed_roles", "poor_leaving_group",
    "unstable_intermediate", "wrong_proton_transfer", "wrong_site", "other",
}
NOT_CAUGHT = "NOT CAUGHT"


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def require_clean_tree():
    if git("status", "--porcelain"):
        sys.exit("working tree is dirty; commit first so the result names the exact code that ran")
    return git("rev-parse", "HEAD")


def expected_of(case):
    exp = case["expected"]
    fs = exp["first_failing_step"]
    return (exp.get("verdict", "pass" if fs == "none" else "fail"), fs, exp["rule_broken"])


def label(expected, actual):
    """expected/actual are (verdict, first_failing_step, rule)."""
    if actual[0] == "blocked":
        return "BLOCKED"
    if actual == expected:
        return "MATCH"
    needs_reasoning = expected[2] in REASONING_RULES or expected[0] == "unsure"
    if needs_reasoning and actual[0] == "pass":
        return NOT_CAUGHT
    return "MISMATCH"


def run(case_file):
    """Run the checker on one case (path relative to the repo root)."""
    case_file = Path(case_file)
    case_text = (ROOT / case_file).read_text()
    case = yaml.safe_load(case_text)
    proc = subprocess.run([sys.executable, "-m", "orgo_checker", case_file.as_posix()],
                          cwd=ROOT, capture_output=True, text=True)
    raw = proc.stdout + (f"\n[stderr]\n{proc.stderr}" if proc.stderr else "")
    try:
        out = json.loads(proc.stdout)
        actual = (out["verdict"], out["first_failing_step"] or "none", out["rule_broken"] or "none")
    except (json.JSONDecodeError, KeyError):
        actual = ("<no parseable output>", None, None)
    expected = expected_of(case)
    result = label(expected, actual) if proc.returncode == 0 else "MISMATCH (checker exited with an error)"
    return {"case": case, "case_file": case_file, "case_text": case_text, "raw": raw,
            "returncode": proc.returncode, "expected": expected, "actual": actual, "label": result}


def write_result(r, commit, now):
    case = r["case"]
    out_path = ROOT / "results" / f"{now:%Y-%m-%d}_{case['id']}_deterministic.md"
    n = 2
    while out_path.exists():  # never overwrite an earlier result; add _run2, _run3, ...
        out_path = ROOT / "results" / f"{now:%Y-%m-%d}_{case['id']}_deterministic_run{n}.md"
        n += 1
    note = ""
    if r["label"] == NOT_CAUGHT:
        note = ("\nNOT CAUGHT means the expected outcome needs chemical reasoning, which this "
                "rule-based version does not do (SPEC.md: AC6/AC7 not built, AC8 partly covered).\n")
    exp, act = r["expected"], r["actual"]
    out_path.write_text(f"""# Result: {case['id']}, rule-based checks

- **Input case:** `{r['case_file'].as_posix()}` ({case['name']})
- **Commit:** `{commit}`
- **Run at:** {now.isoformat(timespec='seconds')}
- **Command:** `python -m orgo_checker {r['case_file'].as_posix()}`
- **Exit code:** {r['returncode']}
- **Expected:** verdict = `{exp[0]}`, first failing step = `{exp[1]}`, rule = `{exp[2]}`
- **Actual:** verdict = `{act[0]}`, first failing step = `{act[1]}`, rule = `{act[2]}`
- **Result:** {r['label']}
{note}
Checks: scope screen, then atom balance, charge balance, valence, unexpected radicals (all code, no AI).
The case's source is `{case['source']['status']}` ({case['source']['citation']}).

## Raw output

```json
{r['raw'].rstrip()}
```

## Input case file (as run)

```yaml
{r['case_text'].rstrip()}
```
""")
    return out_path


def main(case_path):
    commit = require_clean_tree()
    r = run(case_path)
    path = write_result(r, commit, datetime.datetime.now().astimezone())
    print(f"{r['case']['id']}: {r['label']} -> {path.relative_to(ROOT)}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: run_case.py <case.yaml>")
    main(sys.argv[1])
