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


def _overfull_atoms(frag):
    """Plain-language description of atoms with more bonds (H included) than allowed for their charge.

    Used only to word the hint; RDKit's sanitization decides whether there is a valence error.
    The allowed maximum follows RDKit's rule for charged atoms: an ion has the valence of the
    element with the same number of electrons (C- like N: 3; O+ like N: 3).
    """
    table = Chem.GetPeriodicTable()
    mol = _parse(frag)
    found = []
    for atom in mol.GetAtoms():
        bonds = int(round(sum(b.GetBondTypeAsDouble() for b in atom.GetBonds()))) + atom.GetTotalNumHs()
        z = atom.GetAtomicNum() - atom.GetFormalCharge()
        allowed = list(table.GetValenceList(z)) if z > 0 else []
        if not allowed or -1 in allowed:
            continue
        if bonds > max(allowed):
            q = atom.GetFormalCharge()
            charge = "no charge" if q == 0 else f"a charge of {q:+d}"
            name = table.GetElementName(atom.GetAtomicNum()).lower()
            found.append(f"a {name} atom with {charge} ({_neighbors_text(atom, table)}) has {bonds} bonds "
                         f"(counting bonds to H), but it can have at most {max(allowed)}")
    return found


_NUMBER_WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}


def _neighbors_text(atom, table):
    """What an atom is bonded to, in words: 'bonded to one bromine, one carbon, one oxygen and two hydrogens'."""
    counts = Counter(table.GetElementName(n.GetAtomicNum()).lower() for n in atom.GetNeighbors())
    if atom.GetTotalNumHs():
        counts["hydrogen"] += atom.GetTotalNumHs()
    parts = []
    for el in sorted(counts):
        n = counts[el]
        parts.append(f"{_NUMBER_WORDS.get(n, str(n))} {el}{'s' if n > 1 else ''}")
    if not parts:
        return "bonded to nothing"
    listed = parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]
    return "bonded to " + listed


def valence_problems(smiles):
    """Fragments that fail RDKit's valence check, with a plain-language description."""
    problems = []
    for frag in smiles.split("."):
        mol = _parse(frag)
        try:
            Chem.SanitizeMol(mol)
        except Chem.AtomValenceException:
            problems.append({"species": frag, "atoms": _overfull_atoms(frag)})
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
        first = vp[0]
        if first["atoms"]:
            what = "; ".join(first["atoms"])
            where = f"Impossible valence in {cur_label}: {what}. "
        else:  # wording could not be produced (#9 stop rule): fall back to naming the species
            where = (f"Impossible valence in {cur_label}: in {first['species']}, "
                     f"an atom has more bonds than its charge allows. ")
        return results, "valence", (
            where +
            f"If a new bond forms to an atom that is already full, another bond to that atom "
            f"has to break in the same step."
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
