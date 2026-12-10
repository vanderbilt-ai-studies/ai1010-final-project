"""The checker: scope screen first, then the rule-based checks, step by step.

0. Scope screens (code), before any step is checked:
   a. radical/pericyclic wording in the conditions or arrows -> "unsure" (issue #3);
   b. a step whose species change with no charged atom before or after -> "unsure" (issue #7).
1. Per step, against the previous step: atom balance, charge balance, valence,
   unexpected radicals. Stops at the first failing rule of the first failing step (AC4).

This version is rule-based only (SPEC.md). It does not judge whether the arrow
pushing makes chemical sense, so a balanced but chemically wrong step passes.
"""
from . import scope
from .deterministic import check_mechanism


def check(student):
    """student: dict with starting_materials, conditions, initial_species, steps (student input only)."""
    hit = scope.screen(student)
    if hit:
        return {
            "verdict": "unsure", "first_failing_step": None, "rule_broken": None,
            "message": scope.out_of_scope_message(hit),
            "steps_checked": [], "checks_run": ["scope"],
            "scope": {"status": "out_of_scope", **hit},
        }
    hit = scope.structural_screen(student)
    if hit:
        return {
            "verdict": "unsure", "first_failing_step": None, "rule_broken": None,
            "message": scope.no_charge_message(hit),
            "steps_checked": [], "checks_run": ["scope"],
            "scope": {"status": "out_of_scope", **hit},
        }
    report = check_mechanism(student["initial_species"], student["steps"])
    report["checks_run"] = ["scope"] + list(report["checks_run"])
    report["scope"] = {"status": "no_out_of_scope_signal"}
    return report
