"""Run the checker on one case and write a result file to results/

    .venv/bin/python scripts/run_case.py tests/cases/T1.yaml [deterministic|full]

The result file records: the input case (path and its contents), the commit the
run used, the exact command, the raw checker output, and the expected verdict
from the case file next to the actual one. Refuses to run on a dirty working
tree, so the recorded commit is exactly the code and case that ran.
"""
import datetime
import json
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


REASONED_RULES = {
    "missed_rearrangement", "reversed_roles", "poor_leaving_group",
    "unstable_intermediate", "wrong_proton_transfer", "wrong_site", "other",
}


def label(mode, expected, actual):
    """expected/actual are (verdict, first_failing_step, rule)."""
    if actual[0] == "blocked":
        return "BLOCKED"
    if actual == expected:
        return "MATCH"
    needs_reasoned = expected[2] in REASONED_RULES or expected[0] == "unsure"
    if mode == "deterministic" and needs_reasoned and actual[0] == "pass":
        return "NOT CAUGHT (the expected outcome needs the reasoned check, which this run did not include)"
    return "MISMATCH"


def main(case_path, mode="deterministic"):
    if git("status", "--porcelain"):
        sys.exit("working tree is dirty; commit first so the result names the exact code that ran")
    commit = git("rev-parse", "HEAD")
    case_file = Path(case_path)
    case_text = case_file.read_text()
    case = yaml.safe_load(case_text)

    cmd = [sys.executable, "-m", "orgo_checker", "--checks", mode, str(case_file)]
    proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    raw = proc.stdout + (f"\n[stderr]\n{proc.stderr}" if proc.stderr else "")

    exp = case["expected"]
    try:
        out = json.loads(proc.stdout)
        actual = (out["verdict"], out["first_failing_step"] or "none", out["rule_broken"] or "none")
    except (json.JSONDecodeError, KeyError):
        actual = ("<no parseable output>", None, None)
    fs = exp["first_failing_step"]
    expected = (exp.get("verdict", "pass" if fs == "none" else "fail"), fs, exp["rule_broken"])
    match = label(mode, expected, actual) if proc.returncode == 0 else "MISMATCH (checker exited with an error)"

    now = datetime.datetime.now().astimezone()
    out_path = ROOT / "results" / f"{now:%Y-%m-%d}_{case['id']}_{mode}.md"
    run = 2
    while out_path.exists():  # never overwrite an earlier result; add _run2, _run3, ...
        out_path = ROOT / "results" / f"{now:%Y-%m-%d}_{case['id']}_{mode}_run{run}.md"
        run += 1
    scope = ("Only the deterministic checks ran. The reasoned (arrow-pushing) check was not included in this run."
             if mode == "deterministic" else
             "Deterministic checks, then the reasoned check (only for steps that pass the deterministic checks).")
    out_path.write_text(f"""# Result: {case['id']}, {mode} checks

- **Input case:** `{case_file.as_posix()}` ({case['name']})
- **Commit:** `{commit}`
- **Run at:** {now.isoformat(timespec='seconds')}
- **Command:** `{' '.join(['python', '-m', 'orgo_checker', '--checks', mode, case_file.as_posix()])}`
- **Exit code:** {proc.returncode}
- **Expected:** verdict = `{expected[0]}`, first failing step = `{expected[1]}`, rule = `{expected[2]}`
- **Actual:** verdict = `{actual[0]}`, first failing step = `{actual[1]}`, rule = `{actual[2]}`
- **Result:** {match}

{scope}
The case's source is `{case['source']['status']}` ({case['source']['citation']}).

## Raw output

```json
{raw.rstrip()}
```

## Input case file (as run)

```yaml
{case_text.rstrip()}
```
""")
    print(f"{case['id']}: {match} -> {out_path.relative_to(ROOT)}")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3) or (len(sys.argv) == 3 and sys.argv[2] not in ("deterministic", "full")):
        sys.exit("usage: run_case.py <case.yaml> [deterministic|full]")
    main(*sys.argv[1:])
