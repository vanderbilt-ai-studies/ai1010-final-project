# Result: T8, deterministic checks

- **Input case:** `tests/cases/T8.yaml` (SN2-type attack by a cyclopropyl carbanion on a tert-butyl peroxy ester)
- **Commit:** `ee4483b08425001fda4dc8416124924c94c2558a`
- **Run at:** 2026-12-01T16:41:07-06:00
- **Command:** `python -m orgo_checker --checks deterministic tests/cases/T8.yaml`
- **Exit code:** 0
- **Expected:** verdict = `pass`, first failing step = `none`, rule = `none`
- **Actual:** verdict = `pass`, first failing step = `none`, rule = `none`
- **Result:** MATCH

Only the deterministic checks ran. The reasoned (arrow-pushing) check was not included in this run.
The case's source is `confirmed` (Organic Chemistry, 5e (Kortext), Chapter 7, Problem 7.107 part a).

## Raw output

```json
{
  "verdict": "pass",
  "first_failing_step": null,
  "rule_broken": "none",
  "message": "All 1 steps passed the deterministic checks. Only the deterministic checks ran (atom balance, charge balance, valence, radicals). Whether each arrow makes chemical sense was NOT checked.",
  "steps_checked": [
    {
      "n": 1,
      "checks": {
        "atom_balance": "pass",
        "charge_balance": "pass",
        "valence": "pass",
        "radical": "pass"
      }
    }
  ],
  "checks_run": [
    "scope",
    "atom_balance",
    "charge_balance",
    "valence",
    "radical"
  ],
  "scope_note": "Only the deterministic checks ran (atom balance, charge balance, valence, radicals). Whether each arrow makes chemical sense was NOT checked.",
  "scope": {
    "status": "no_out_of_scope_signal"
  }
}
```

## Input case file (as run)

```yaml
id: T8
name: "SN2-type attack by a cyclopropyl carbanion on a tert-butyl peroxy ester"
acceptance_criteria: [AC5]
mechanism_type: SN2
source:
  citation: "Organic Chemistry, 5e (Kortext), Chapter 7, Problem 7.107 part a"
  status: confirmed
notes: "Stereochemistry is NOT checked (the checker compares atoms, charge, valence, and radicals only). MgCl+ is treated as a counterion and left out of the SMILES, as the book does."
starting_materials: ["[CH-]1CC1", "CC(C)(C)OOC(C)=O"]
conditions: "cyclopropyl carbanion (MgCl+ counterion)"
initial_species: "[CH-]1CC1.CC(C)(C)OOC(C)=O"
steps:
  - n: 1
    arrows: "carbanion attacks the O bonded to tert-butyl, acetate leaves"
    species: "C1CC1OC(C)(C)C.CC(=O)[O-]"
expected:
  first_failing_step: "none"
  rule_broken: none
  explanation: "Correct mechanism from the textbook solution. Every step should pass all deterministic checks; any flag is a false alarm (AC5)."
reference_mechanism: "Same as the step above (textbook, Problem 7.107 part a)."
```
