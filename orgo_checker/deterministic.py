"""Deterministic (code-only) mechanism checks, per SPEC.md.

Each step is compared to the PREVIOUS step (step 1 to the starting mixture).
Checks run in a fixed order and stop at the first rule that fails:
    1. atom_balance    same elements and counts (H included) as the previous step
    2. charge_balance  same total formal charge as the previous step
    3. valence         every atom passes RDKit's valence rules
    4. radical         no unpaired electrons (all in-scope mechanisms are ionic)
The checker stops at the first failing step and never looks at later steps (AC4).
It only sees the student's input, never the case's expected answer or reference
mechanism, so it cannot reveal the full mechanism (AC9).
"""
from collections import Counter

from rdkit import Chem, RDLogger

RDLogger.DisableLog("rdApp.*")

CHECK_ORDER = ["atom_balance", "charge_balance", "valence", "radical"]
SCOPE_NOTE = (
    "Only the deterministic checks ran (atom balance, charge balance, valence, radicals). "
    "Whether each arrow makes chemical sense was NOT checked."
)


class ParseError(Exception):
    pass


def _parse(smiles):
    mol = Chem.MolFromSmiles(smiles, sanitize=False)
    if mol is None:
        raise ParseError(f"could not read SMILES '{smiles}'")
    mol.UpdatePropertyCache(strict=False)
    return mol


def atom_counts(smiles):
    counts = Counter()
    for atom in _parse(smiles).GetAtoms():
        counts[atom.GetSymbol()] += 1
        counts["H"] += atom.GetTotalNumHs()
    return counts


def total_charge(smiles):
    return sum(a.GetFormalCharge() for a in _parse(smiles).GetAtoms())


def valence_problems(smiles):
    """Fragments that fail RDKit's valence check, with RDKit's message."""
    problems = []
    for frag in smiles.split("."):
        mol = _parse(frag)
        try:
            Chem.SanitizeMol(mol)
        except Chem.AtomValenceException as e:
            problems.append({"species": frag, "detail": str(e).strip()})
        except Chem.MolSanitizeException as e:
            raise ParseError(f"RDKit could not process '{frag}': {str(e).strip()}")
    return problems


def radical_species(smiles):
    """Fragments with unpaired electrons (call only after valence passes)."""
    found = []
    for frag in smiles.split("."):
        mol = Chem.MolFromSmiles(frag)
        n = sum(a.GetNumRadicalElectrons() for a in mol.GetAtoms())
        if n:
            found.append({"species": frag, "unpaired_electrons": n})
    return found


def _fmt_charge(q):
    return f"+{q}" if q > 0 else str(q)


def _atom_diff_text(before, after):
    parts = []
    for el in sorted(set(before) | set(after)):
        d = after[el] - before[el]
        if d > 0:
            parts.append(f"{d} more {el}")
        elif d < 0:
            parts.append(f"{-d} fewer {el}")
    return ", ".join(parts)


def _run_checks(prev_smiles, cur_smiles, prev_label, cur_label):
    """Return (results_by_check, failing_rule, message)."""
    results = {c: "not_run" for c in CHECK_ORDER}

    before, after = atom_counts(prev_smiles), atom_counts(cur_smiles)
    if before != after:
        results["atom_balance"] = "fail"
        return results, "atom_balance", (
            f"Atoms are not conserved: {cur_label} has {_atom_diff_text(before, after)} "
            f"than {prev_label}. A mechanism step only moves electrons; no atoms should "
            f"appear or disappear. Compare the species in {cur_label} with {prev_label}."
        )
    results["atom_balance"] = "pass"

    q0, q1 = total_charge(prev_smiles), total_charge(cur_smiles)
    if q0 != q1:
        results["charge_balance"] = "fail"
        return results, "charge_balance", (
            f"Charge is not conserved: total charge is {_fmt_charge(q0)} in {prev_label} "
            f"but {_fmt_charge(q1)} in {cur_label}. Re-check the formal charges on the atoms "
            f"whose bonds changed in this step (where did the electron pair go?)."
        )
    results["charge_balance"] = "pass"

    vp = valence_problems(cur_smiles)
    if vp:
        results["valence"] = "fail"
        species = ", ".join(p["species"] for p in vp)
        return results, "valence", (
            f"Impossible valence in {cur_label}: {species} has an atom with more bonds than "
            f"its charge allows (RDKit: {vp[0]['detail']}). If a new bond forms to an atom "
            f"that is already full, another bond to that atom has to break in the same step."
        )
    results["valence"] = "pass"

    rs = radical_species(cur_smiles)
    if rs:
        results["radical"] = "fail"
        species = ", ".join(r["species"] for r in rs)
        return results, "radical", (
            f"Unexpected unpaired electron in {cur_label}: {species}. The mechanisms in scope "
            f"are ionic: when a bond breaks, both electrons go to one atom, which then carries "
            f"a charge."
        )
    results["radical"] = "pass"
    return results, None, None


def check_mechanism(initial_species, steps):
    """Check a student's mechanism.

    initial_species: dot-separated SMILES of everything present before step 1.
    steps: list of {"n": int, "species": SMILES of everything present after the step, ...}.
    """
    report = {
        "verdict": None,
        "first_failing_step": None,
        "rule_broken": None,
        "message": None,
        "steps_checked": [],
        "checks_run": CHECK_ORDER,
        "scope_note": SCOPE_NOTE,
    }
    try:
        # The starting mixture is assumed correct (SPEC.md), but if it can't be read
        # or is itself impossible, say so instead of guessing (AC8).
        if valence_problems(initial_species) or radical_species(initial_species):
            report.update(verdict="unsure", message=(
                "The starting mixture itself has an impossible valence or an unpaired "
                "electron, so the steps cannot be checked against it."))
            return report

        prev, prev_label = initial_species, "the starting mixture"
        for step in steps:
            n = step["n"]
            label = f"step {n}"
            results, rule, msg = _run_checks(prev, step["species"], prev_label, label)
            report["steps_checked"].append({"n": n, "checks": results})
            if rule:
                report.update(verdict="fail", first_failing_step=n, rule_broken=rule, message=msg)
                return report  # stop at the first failing step (AC4)
            prev, prev_label = step["species"], label
    except ParseError as e:
        report.update(verdict="unsure", message=f"Could not check this input: {e}.")
        return report

    report.update(verdict="pass", rule_broken="none", message=(
        f"All {len(steps)} steps passed the deterministic checks. " + SCOPE_NOTE))
    return report
