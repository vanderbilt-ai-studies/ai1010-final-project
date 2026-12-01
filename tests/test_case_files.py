"""Checks that every case file in tests/cases/ follows the SPEC.md case template.

This does NOT run the mechanism checker (not implemented yet). It only makes
sure the cases are complete and their SMILES can be read, so a later checker
run is testing the chemistry and not a typo in a case file.
"""
from pathlib import Path

import pytest
import yaml
from rdkit import Chem, RDLogger

RDLogger.DisableLog("rdApp.*")

CASES_DIR = Path(__file__).parent / "cases"
CASE_FILES = sorted(CASES_DIR.glob("*.yaml"))

REQUIRED = [
    "id", "name", "acceptance_criteria", "mechanism_type", "source",
    "starting_materials", "conditions", "initial_species", "steps",
    "expected", "reference_mechanism",
]
MECHANISM_TYPES = {
    "SN1", "SN2", "E1", "E2", "proton_transfer", "carbonyl_addition", "electrophilic_addition",
    "out_of_scope",  # deliberately outside SPEC coverage (AC8 cases)
}
DETERMINISTIC_RULES = {"atom_balance", "charge_balance", "valence", "radical"}
REASONED_RULES = {
    "missed_rearrangement", "reversed_roles", "poor_leaving_group",
    "unstable_intermediate", "wrong_proton_transfer", "wrong_site", "other",
}
RULES = DETERMINISTIC_RULES | REASONED_RULES | {"none"}


def load(path):
    with open(path) as f:
        return yaml.safe_load(f)


def parses(smiles):
    # sanitize=False: some cases contain deliberately impossible valences (e.g. T4),
    # which is exactly what the checker must catch. Here we only check the text is valid SMILES.
    return Chem.MolFromSmiles(smiles, sanitize=False) is not None


def test_cases_exist():
    ids = {load(p)["id"] for p in CASE_FILES}
    assert {f"T{i}" for i in range(1, 19)} <= ids


@pytest.mark.parametrize("path", CASE_FILES, ids=lambda p: p.stem)
def test_case_template(path):
    case = load(path)
    missing = [k for k in REQUIRED if k not in case]
    assert not missing, f"missing fields: {missing}"
    assert case["id"] == path.stem
    assert case["mechanism_type"] in MECHANISM_TYPES
    assert case["source"].get("citation") and case["source"].get("status") in {"unconfirmed", "confirmed"}
    assert "TODO" not in case["source"]["citation"] or case["source"]["status"] == "unconfirmed"
    if "notes" in case:
        assert isinstance(case["notes"], str) and case["notes"].strip()

    steps = case["steps"]
    assert steps, "no steps"
    assert [s["n"] for s in steps] == list(range(1, len(steps) + 1))
    for s in steps:
        assert s.get("arrows") and s.get("species")

    exp = case["expected"]
    assert exp["rule_broken"] in RULES
    fs = exp["first_failing_step"]
    assert fs == "none" or (isinstance(fs, int) and 1 <= fs <= len(steps))
    assert (fs == "none") == (exp["rule_broken"] == "none")
    verdict = exp.get("verdict", "pass" if fs == "none" else "fail")
    assert verdict in {"pass", "fail", "unsure"}
    assert (verdict == "fail") == (fs != "none")
    assert exp.get("explanation")


@pytest.mark.parametrize("path", CASE_FILES, ids=lambda p: p.stem)
def test_case_smiles_parse(path):
    case = load(path)
    smiles = list(case["starting_materials"]) + [case["initial_species"]]
    smiles += [s["species"] for s in case["steps"]]
    bad = [s for s in smiles if not parses(s)]
    assert not bad, f"unparseable SMILES: {bad}"
