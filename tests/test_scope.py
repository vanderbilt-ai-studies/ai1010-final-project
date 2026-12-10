"""Tests for the scope check (issue #3). No API calls."""
import glob

import yaml

from orgo_checker import scope
from orgo_checker.__main__ import student_input
from orgo_checker.pipeline import check


def case(n):
    return student_input(yaml.safe_load(open(f"tests/cases/T{n}.yaml")))


def mk(conditions, arrows):
    return {"conditions": conditions, "initial_species": "C", "starting_materials": [],
            "steps": [{"n": 1, "arrows": arrows, "species": "C"}]}


def test_t18_radical_case_is_out_of_scope():
    hit = scope.screen(case(18))
    assert hit and hit["kind"] == "radical"


def test_no_other_case_triggers_the_screen():
    # Guards against false positives on the 17 in-scope or closed-shell cases.
    hits = [p for p in glob.glob("tests/cases/T*.yaml")
            if scope.screen(student_input(yaml.safe_load(open(p))))]
    assert [p.split("/")[-1] for p in hits] == ["T18.yaml"]


def test_keywords():
    assert scope.screen(mk("NBS, hv", "H abstraction"))["kind"] == "radical"
    assert scope.screen(mk("ROOR, HBr", "anti-Markovnikov addition"))["kind"] == "radical"
    assert scope.screen(mk("heat", "Diels-Alder [4+2] cycloaddition"))["kind"] == "pericyclic"
    # Words that merely contain a keyword must not trigger it.
    assert scope.screen(mk("H2O, heat", "a lone pair on O attacks; the C-Br bond breaks heterolytically")) is None
    assert scope.screen(mk("lightly acidic water", "proton transfer")) is None


def test_returns_unsure_before_radical_rule():
    r = check(case(18))
    assert (r["verdict"], r["first_failing_step"], r["rule_broken"]) == ("unsure", None, None)
    assert r["steps_checked"] == []


def test_in_scope_cases_unchanged():
    assert check(case(3))["rule_broken"] == "charge_balance"  # radical-encoded charge error still caught
    assert check(case(5))["first_failing_step"] == 2


# --- No-charge screen (issue #7) ---

def test_no_charge_screen_flags_t17_and_t19():
    for n in (17, 19):
        hit = scope.structural_screen(case(n))
        assert hit == {"kind": "no_charge", "step": 1}
        r = check(case(n))
        assert (r["verdict"], r["first_failing_step"], r["rule_broken"]) == ("unsure", None, None)
        assert r["steps_checked"] == []


def test_no_charge_screen_leaves_polar_cases_alone():
    # Every in-scope case (T1-T16) has a charged species around each step, so none is flagged.
    for n in range(1, 17):
        assert scope.structural_screen(case(n)) is None, n


def test_no_charge_screen_rules():
    def one(start, end):
        return {"initial_species": start, "steps": [{"n": 1, "species": end}]}
    assert scope.structural_screen(one("C=CC=C.C=C", "C1=CCCCC1"))["kind"] == "no_charge"
    # Charged on either side -> polar step, not flagged.
    assert scope.structural_screen(one("CBr.[OH-]", "CO.[Br-]")) is None
    # Same molecules written differently -> nothing changed, not flagged.
    assert scope.structural_screen(one("OCC", "CCO")) is None
    # Unreadable SMILES are left to the per-step checks.
    assert scope.structural_screen(one("C((", "CC")) is None
