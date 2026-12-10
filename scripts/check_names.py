"""Source check: do the SMILES in the case files encode the compounds the cases claim?

    .venv/bin/python scripts/check_names.py            # print the table
    .venv/bin/python scripts/check_names.py --record   # also write results/<date>_compound_names.md (clean tree)

For each key molecule, asks PubChem (NIH, https://pubchem.ncbi.nlm.nih.gov) for the IUPAC
name of the SMILES and compares it with the name the case claims. Only the SMILES strings
are sent. This checks the SMILES, not the textbook: it cannot show that a case matches
the book's drawing.
"""
import datetime
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_case  # noqa: E402

ROOT = run_case.ROOT
URL = "https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/smiles/{}/property/IUPACName/JSON"

# (case, role, SMILES as written in the case file, name the case claims)
CLAIMS = [
    ("T6", "substrate (R = CH3)", "CCCCCCC(C)OS(=O)(=O)OC", "methyl octan-2-yl sulfate"),
    ("T6", "product", "CCCCCCC(C)O", "octan-2-ol"),
    ("T7", "substrate", "C1CC1OC(C)(C)C", "tert-butyl cyclopropyl ether"),
    ("T7", "product", "CC(C)(C)O", "2-methylpropan-2-ol"),
    ("T8", "substrate", "CC(C)(C)OOC(C)=O", "tert-butyl peroxyacetate"),
    ("T8", "product", "C1CC1OC(C)(C)C", "tert-butyl cyclopropyl ether"),
    ("T9", "substrate", "BrC1C=CCC1", "3-bromocyclopentene"),
    ("T9", "product", "BrC1CCCC1Br", "1,2-dibromocyclopentane"),
    ("T10", "substrate", "CC(C)(C)Br", "2-bromo-2-methylpropane"),
    ("T10", "product", "C=C(C)C", "2-methylprop-1-ene"),
    ("T11", "substrate", "CC(C)(Br)C(C)CC", "2-bromo-2,3-dimethylpentane"),
    ("T11", "product", "CC(C)=C(C)CC", "2,3-dimethylpent-2-ene"),
    ("T12", "product", "CCC(C)(O)C(C)C", "2,3-dimethylpentan-3-ol"),
    ("T13", "substrate", "CC(Br)C(C)C", "2-bromo-3-methylbutane"),
    ("T13", "student's product", "CC(O)C(C)C", "3-methylbutan-2-ol"),
    ("T14", "product", "CCC(C)(C)O", "2-methylbutan-2-ol"),
    # Added 2026-12-10 so every case's key molecules are checked, not only T6-T14.
    ("T1", "substrate", "CBr", "bromomethane"),
    ("T1", "student's product", "CCO", "ethanol"),
    ("T2", "substrate", "CC(C)(C)Br", "2-bromo-2-methylpropane"),
    ("T2", "student's product", "CCC(C)(C)O", "2-methylbutan-2-ol"),
    ("T3", "product", "COC(C)(C)C", "2-methoxy-2-methylpropane"),
    ("T4", "product", "CO", "methanol"),
    ("T5", "substrate", "CC(C)(C)O", "2-methylpropan-2-ol"),
    ("T5", "product", "C=C(C)C", "2-methylprop-1-ene"),
    ("T15", "substrate", "CC(=O)O", "acetic acid"),
    ("T16", "product", "COC", "methoxymethane"),
    ("T17", "diene", "C=CC=C", "buta-1,3-diene"),
    ("T17", "product", "C1=CCCCC1", "cyclohexene"),
    ("T18", "product", "CBr", "bromomethane"),
    ("T19", "substrate", "C=CC(C)C(C)C=C", "3,4-dimethylhexa-1,5-diene"),
    ("T19", "product", "CC=CCCC=CC", "octa-2,6-diene"),
]


def pubchem_name(smiles):
    try:
        with urllib.request.urlopen(URL.format(urllib.parse.quote(smiles, safe="")), timeout=30) as resp:
            data = json.load(resp)
        return data["PropertyTable"]["Properties"][0].get("IUPACName", "(no name)")
    except (urllib.error.URLError, KeyError, IndexError, ValueError) as e:
        return f"ERROR: {type(e).__name__}"


def main(argv):
    record = argv == ["--record"]
    commit = run_case.require_clean_tree() if record else run_case.git("rev-parse", "HEAD")
    now = datetime.datetime.now().astimezone()
    rows = []
    for case, role, smi, claim in CLAIMS:
        got = pubchem_name(smi)
        verdict = ("SAME" if got.lower() == claim.lower() else
                   "BLOCKED" if got.startswith("ERROR") else "DIFFERENT NAME: check by hand")
        rows.append((case, role, smi, claim, got, verdict))
        print(f"{case:<4} {role:<20} {smi:<26} claim: {claim:<30} PubChem: {got:<34} {verdict}")
    if record:
        lines = [
            "# Result: compound-name check against PubChem (source check)",
            "",
            f"- **Commit:** `{commit}`",
            f"- **Run at:** {now.isoformat(timespec='seconds')}",
            "- **Command:** `python scripts/check_names.py --record`",
            "- **Source:** PubChem PUG REST, IUPAC name for each SMILES (only the SMILES were sent)",
            "- **What this shows:** whether each SMILES in a case file is the compound the case names. "
            "It does **not** show that the case matches the textbook's drawing.",
            "",
            "| Case | Role | SMILES | Name the case claims | PubChem IUPAC name (raw) | Result |",
            "|---|---|---|---|---|---|",
        ]
        lines += [f"| {r[0]} | {r[1]} | `{r[2]}` | {r[3]} | {r[4]} | {r[5]} |" for r in rows]
        lines.append("")
        out = ROOT / "results" / f"{now:%Y-%m-%d}_compound_names.md"
        out.write_text("\n".join(lines))
        print(f"Wrote {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
