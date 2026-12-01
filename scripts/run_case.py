"""Run the deterministic checker on one case and write a result file to results/.

    .venv/bin/python scripts/run_case.py tests/cases/T1.yaml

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


def main(case_path):
    if git("status", "--porcelain"):
        sys.exit("working tree is dirty; commit first so the result names the exact code that ran")
    commit = git("rev-parse", "HEAD")
    case_file = Path(case_path)
    case_text = case_file.read_text()
    case = yaml.safe_load(case_text)

    cmd = [sys.executable, "-m", "orgo_checker", str(case_file)]
    proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    raw = proc.stdout + (f"\n[stderr]\n{proc.stderr}" if proc.stderr else "")

    exp = case["expected"]
    try:
        out = json.loads(proc.stdout)
        actual = (out["first_failing_step"] or "none", out["rule_broken"])
    except (json.JSONDecodeError, KeyError):
        actual = ("<no parseable output>", None)
    expected = (exp["first_failing_step"], exp["rule_broken"])
    match = "MATCH" if (proc.returncode == 0 and actual == expected) else "MISMATCH"

    now = datetime.datetime.now().astimezone()
    out_path = ROOT / "results" / f"{now:%Y-%m-%d}_{case['id']}_deterministic.md"
    out_path.write_text(f"""# Result: {case['id']}, deterministic checker

- **Input case:** `{case_file.as_posix()}` ({case['name']})
- **Commit:** `{commit}`
- **Run at:** {now.isoformat(timespec='seconds')}
- **Command:** `{' '.join(['python', '-m', 'orgo_checker', case_file.as_posix()])}`
- **Exit code:** {proc.returncode}
- **Expected:** first failing step = `{expected[0]}`, rule = `{expected[1]}`
- **Actual:** first failing step = `{actual[0]}`, rule = `{actual[1]}`
- **Verdict:** {match}

Only the deterministic checks ran. The reasoned (arrow-pushing) check is not built.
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
    main(sys.argv[1])
