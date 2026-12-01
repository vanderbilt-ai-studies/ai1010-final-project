"""Full check: deterministic checks, then the reasoned check, step by step.

For each step in order:
  1. Deterministic checks (atoms, charge, valence, radicals) against the previous step.
     A failure stops here and is reported; the reasoned check does not run.
  2. Reasoned check, only if step 1 passed. fail, unsure, or blocked stops here.
Later steps are never examined once a step stops the run (AC4).
"""
from . import reasoned
from .deterministic import CHECK_ORDER, check_mechanism

SCOPE_NOTE = (
    "Checks run: atom balance, charge balance, valence, radicals (code), then a reasoned "
    "check of the arrow pushing (AI). Stereochemistry, kinetics, and yields are NOT checked."
)


def check_full(student, reasoned_check=reasoned.check_step):
    steps = student["steps"]
    report = {
        "verdict": None,
        "first_failing_step": None,
        "rule_broken": None,
        "failed_check": None,
        "message": None,
        "steps_checked": [],
        "checks_run": CHECK_ORDER + ["reasoned"],
        "scope_note": SCOPE_NOTE,
    }

    start = check_mechanism(student["initial_species"], [])
    if start["verdict"] == "unsure":
        report.update(verdict="unsure", message=start["message"])
        return report

    for i, step in enumerate(steps):
        det = check_mechanism(student["initial_species"], steps[: i + 1])
        det_checks = det["steps_checked"][-1]["checks"] if det["steps_checked"] else {}
        entry = {"n": step["n"], "checks": dict(det_checks, reasoned="not_run")}

        if det["verdict"] == "unsure":
            report["steps_checked"].append(entry)
            report.update(verdict="unsure", message=det["message"])
            return report
        if det["verdict"] == "fail":
            report["steps_checked"].append(entry)
            report.update(verdict="fail", first_failing_step=step["n"], rule_broken=det["rule_broken"],
                          failed_check="deterministic", message=det["message"])
            return report

        r = reasoned_check(student, i)
        entry["checks"]["reasoned"] = r["status"]
        report["steps_checked"].append(entry)
        if r["status"] == "pass":
            continue
        if r["status"] == "fail":
            report.update(verdict="fail", first_failing_step=step["n"], rule_broken=r["rule"],
                          failed_check="reasoned", message=f"Step {step['n']}: {r['message']}")
        elif r["status"] == "unsure":
            report.update(verdict="unsure",
                          message=f"Unsure at step {step['n']}: {r['message']} "
                                  f"Steps before it passed; step {step['n']} passed the deterministic checks.")
        else:  # blocked
            report.update(verdict="blocked",
                          message=f"Blocked at step {step['n']}: {r['message']} "
                                  f"Steps before it passed all checks; step {step['n']} passed the "
                                  f"deterministic checks. No verdict was reached.")
        return report

    report.update(verdict="pass", rule_broken="none", message=(
        f"All {len(steps)} steps passed every check that ran. " + SCOPE_NOTE))
    return report
