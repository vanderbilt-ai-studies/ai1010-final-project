"""Unit tests for the deterministic checks on small hand-made inputs.

These are separate from the T-cases: they check that each rule fires (and only
fires) when it should. The T-case runs are recorded in results/.
"""
from orgo_checker.deterministic import check_mechanism

SN2_OK = [{"n": 1, "species": "CO.[Br-]"}]


def test_correct_single_step_passes():
    r = check_mechanism("CBr.[OH-]", SN2_OK)
    assert r["verdict"] == "pass" and r["rule_broken"] == "none"
    assert "NOT checked" in r["message"]


def test_atom_balance_fires_first():
    # extra CH2 AND a charge change: only atom_balance is reported
    r = check_mechanism("CBr.[OH-]", [{"n": 1, "species": "CCO.[Br]"}])
    assert (r["first_failing_step"], r["rule_broken"]) == (1, "atom_balance")
    assert r["steps_checked"][0]["checks"]["charge_balance"] == "not_run"


def test_charge_balance():
    r = check_mechanism("CBr.[OH-]", [{"n": 1, "species": "CO.[Br]"}])
    assert r["rule_broken"] == "charge_balance"


def test_valence():
    r = check_mechanism("CBr.[OH-]", [{"n": 1, "species": "O[CH3-]Br"}])
    assert r["rule_broken"] == "valence"
    # Plain-language hint (issue #6): names the element, charge, bond count and limit; no raw RDKit text.
    msg = r["message"]
    assert "carbon atom with a charge of -1" in msg and "has 5 bonds" in msg and "at most 3" in msg
    assert "RDKit" not in msg and "atom #" not in msg
    # Issue #9: the atom is described in words (what it is bonded to), not as SMILES.
    assert "bonded to one bromine, three hydrogens and one oxygen" in msg
    assert "O[CH3-]Br" not in msg


def test_valence_hint_has_no_smiles_t21():
    # Issue #9 acceptance: the T21 hint contains no SMILES of the step's species.
    species = "CCC[CH2-](O)Br"
    r = check_mechanism("CCCCBr.[OH-]", [{"n": 1, "species": species}, {"n": 2, "species": "CCCCO.[Br-]"}])
    assert (r["first_failing_step"], r["rule_broken"]) == (1, "valence")
    assert species not in r["message"] and "[" not in r["message"]
    assert "bonded to one bromine, one carbon, two hydrogens and one oxygen" in r["message"]


def test_valence_wording_helper():
    from orgo_checker.deterministic import _overfull_atoms
    assert _overfull_atoms("CC(C)(C)(C)C") == [
        "a carbon atom with no charge (bonded to five carbons) has 5 bonds (counting bonds to H), "
        "but it can have at most 4"]
    # Valid ions are not described as over-full.
    for ok in ["C[C+](C)C", "C1CC2[Br+]C2C1", "C[N+](C)(C)C", "CC(O)=[OH+]"]:
        assert _overfull_atoms(ok) == []


def test_radical_with_balanced_charge():
    # homolysis: atoms and charge balance, but two radicals appear
    r = check_mechanism("CC(C)(C)Br", [{"n": 1, "species": "C[C](C)C.[Br]"}])
    assert r["rule_broken"] == "radical"


def test_compares_to_previous_step_not_start():
    # step 1 wrong (+1), step 2 consistent with step 1 -> only step 1 fails
    steps = [{"n": 1, "species": "C[C+](C)C.[Br].O"}, {"n": 2, "species": "CC(C)(C)[OH2+].[Br]"}]
    r = check_mechanism("CC(C)(C)Br.O", steps)
    assert r["first_failing_step"] == 1
    assert len(r["steps_checked"]) == 1  # stopped, step 2 never examined


def test_unreadable_smiles_is_unsure():
    r = check_mechanism("CBr.[OH-]", [{"n": 1, "species": "C(("}])
    assert r["verdict"] == "unsure"
