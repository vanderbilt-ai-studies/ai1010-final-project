"""Full check: scope check, then deterministic and reasoned checks, step by step.

0. Scope check (code): radical/pericyclic wording in conditions or arrows -> unsure,
   and no step is checked (issue #3).
For each step in order:
  1. Deterministic checks (atoms, charge, valence, radicals) against the previous step.
     A failure stops here and is reported; the reasoned check does not run.
  2. Reasoned check, only if step 1 passed. fail, unsure, or blocked stops here.
Later steps are never examined once a step stops the run (AC4).
"""
from . import reasoned, scope
from .deterministic import CHECK_ORDER, check_mechanism

SCOPE_NOTE = (
    "Checks run: atom balance, charge balance, valence, radicals (code), then a reasoned "
    "check of the arrow pushing (AI). Stereochemistry, kinetics, and yields are NOT checked."
)


def _scope_unsure(report, hit):
    report.update(verdict="unsure", first_failing_step=None, rule_broken=None,
                  message=scope.out_of_scope_message(hit), scope={"status": "out_of_scope", **hit})
    return report


def check_deterministic(student):
    """Scope check, then the deterministic checks only (no API)."""
    hit = scope.screen(student)
    if hit:
        empty = {"verdict": None, "first_failing_step": None, "rule_broken": None, "message": None,
                 "steps_checked": [], "checks_run": ["scope"]}
        return _scope_unsure(empty, hit)
    report = check_mechanism(student["initial_species"], student["steps"])
    report["checks_run"] = ["scope"] + list(report["checks_run"])
    report["scope"] = {"status": "no_out_of_scope_signal"}
    return report


def check_full(student, reasoned_check=reasoned.check_step):
    steps = student["steps"]
    report = {
        "verdict": None,
        "first_failing_step": None,
        "rule_broken": None,
        "failed_check": None,
        "message": None,
        "steps_checked": [],
        "checks_run": ["scope"] + CHECK_ORDER + ["reasoned"],
        "scope_note": SCOPE_NOTE,
    }

    hit = scope.screen(student)
    if hit:
        report["checks_run"] = ["scope"]
        return _scope_unsure(report, hit)
    report["scope"] = {"status": "no_out_of_scope_signal"}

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
