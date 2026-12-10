"""Scope check (code), run before any step is checked. See SPEC.md, Intended behavior 2.

The checker covers ionic (polar) mechanisms only. If the conditions or the
student's arrow descriptions name a radical or pericyclic mechanism, the right
answer is "unsure (out of scope)", not a verdict on the steps. Without this
check, the deterministic radical rule would call a correct radical mechanism
wrong (issue #3, test case T18).

Two screens, both code:
- screen(): keywords in the conditions and arrow text. It only catches
  mechanisms described in these words.
- structural_screen(): no-charge check (issue #7). Every in-scope mechanism is
  polar, so a step whose species change while no atom carries a formal charge,
  before or after, is not a polar step. It reads only the SMILES, so it catches
  out-of-scope steps that don't name themselves (T17, T19).
Anything both miss goes on to the per-step checks.
"""
import re

from rdkit import Chem, RDLogger

RDLogger.DisableLog("rdApp.*")

SIGNALS = {
    "radical": [
        r"light", r"h\s?v", r"hν", r"uv", r"peroxides?", r"roor", r"aibn",
        r"homoly\w*", r"radicals?",
    ],
    "pericyclic": [
        r"cycloadditions?", r"diels[\s-]alder", r"pericyclic", r"electrocyclic",
        r"sigmatropic", r"\[\s*[24]\s*\+\s*[24]\s*\]",
    ],
}
_PATTERNS = {
    kind: re.compile(r"(?<![\w\[])(?:" + "|".join(words) + r")(?![\w\]])", re.IGNORECASE)
    for kind, words in SIGNALS.items()
}


def screen(student):
    """Return None if nothing out of scope was found, else {"kind": ..., "matches": [...]}.

    Looks only at the student's conditions and arrow descriptions.
    """
    texts = [student.get("conditions") or ""] + [s.get("arrows") or "" for s in student["steps"]]
    joined = " | ".join(texts)
    for kind, pattern in _PATTERNS.items():
        found = sorted({m.group(0).strip().lower() for m in pattern.finditer(joined)})
        if found:
            return {"kind": kind, "matches": found}
    return None


def out_of_scope_message(hit):
    words = ", ".join(f"'{w}'" for w in hit["matches"])
    return (
        f"Unsure: this looks like a {hit['kind']} mechanism (your conditions or arrows mention {words}). "
        "The checker only covers ionic mechanisms (SN1, SN2, E1, E2, acid/base proton transfer, "
        "carbonyl addition, electrophilic addition to alkenes), so it did not check any steps."
    )


def _charged(smiles):
    mol = Chem.MolFromSmiles(smiles, sanitize=False)
    if mol is None:
        return None
    return any(a.GetFormalCharge() != 0 for a in mol.GetAtoms())


def _canonical_set(smiles):
    out = []
    for frag in smiles.split("."):
        mol = Chem.MolFromSmiles(frag, sanitize=False)
        if mol is None:
            return None
        out.append(Chem.MolToSmiles(mol))
    return sorted(out)


def structural_screen(student):
    """Return None, or {"kind": "no_charge", "step": n} for the first step whose species
    changed while no atom carries a formal charge before or after it (issue #7).
    Unreadable SMILES are left to the per-step checks, which report them."""
    prev = student["initial_species"]
    for step in student["steps"]:
        cur = step["species"]
        before, after = _charged(prev), _charged(cur)
        if before is None or after is None:
            return None
        if not before and not after and _canonical_set(prev) != _canonical_set(cur):
            return {"kind": "no_charge", "step": step["n"]}
        prev = cur
    return None


def no_charge_message(hit):
    return (
        f"Unsure: in step {hit['step']} the molecules change, but no atom carries a charge before "
        "or after it, so no polar (ionic) step happened. That usually means a pericyclic or radical "
        "step, which this checker does not cover (SN1, SN2, E1, E2, acid/base proton transfer, "
        "carbonyl addition, electrophilic addition to alkenes). If your mechanism is polar, check "
        "whether you left out the charges. No steps were checked."
    )
