# Result: T6, deterministic checks

- **Input case:** `tests/cases/T6.yaml` (SN2 twice: dioxane displaces methyl sulfate, then water displaces dioxane, giving 2-octanol)
- **Commit:** `ee4483b08425001fda4dc8416124924c94c2558a`
- **Run at:** 2026-12-01T16:41:07-06:00
- **Command:** `python -m orgo_checker --checks deterministic tests/cases/T6.yaml`
- **Exit code:** 0
- **Expected:** verdict = `pass`, first failing step = `none`, rule = `none`
- **Actual:** verdict = `pass`, first failing step = `none`, rule = `none`
- **Result:** MATCH

Only the deterministic checks ran. The reasoned (arrow-pushing) check was not included in this run.
The case's source is `confirmed` (Organic Chemistry, 5e (Kortext), Chapter 7, Problem 7.106 and its solution).

## Raw output

```json
{
  "verdict": "pass",
  "first_failing_step": null,
  "rule_broken": "none",
  "message": "All 3 steps passed the deterministic checks. Only the deterministic checks ran (atom balance, charge balance, valence, radicals). Whether each arrow makes chemical sense was NOT checked.",
  "steps_checked": [
    {
      "n": 1,
      "checks": {
        "atom_balance": "pass",
        "charge_balance": "pass",
        "valence": "pass",
        "radical": "pass"
      }
    },
    {
      "n": 2,
      "checks": {
        "atom_balance": "pass",
        "charge_balance": "pass",
        "valence": "pass",
        "radical": "pass"
      }
    },
    {
      "n": 3,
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
id: T6
name: "SN2 twice: dioxane displaces methyl sulfate, then water displaces dioxane, giving 2-octanol"
acceptance_criteria: [AC5]
mechanism_type: SN2
source:
  citation: "Organic Chemistry, 5e (Kortext), Chapter 7, Problem 7.106 and its solution"
  status: confirmed
notes: "Stereochemistry is NOT checked (the checker compares atoms, charge, valence, and radicals only). The book draws the sulfate's attached group as a generic R; CH3 is used here so the SMILES is concrete."
starting_materials: ["CCCCCCC(C)OS(=O)(=O)OC", "C1COCCO1"]
conditions: "1,4-dioxane, H2O"
initial_species: "CCCCCCC(C)OS(=O)(=O)OC.C1COCCO1.O.O"
steps:
  - n: 1
    arrows: "dioxane O attacks the carbon, sulfate leaves, oxonium ion forms"
    species: "CCCCCCC(C)[O+]1CCOCC1.COS(=O)(=O)[O-].O.O"
  - n: 2
    arrows: "water attacks from the back side, dioxane leaves"
    species: "CCCCCCC(C)[OH2+].C1COCCO1.COS(=O)(=O)[O-].O"
  - n: 3
    arrows: "water deprotonates, giving 2-octanol"
    species: "CCCCCCC(C)O.[OH3+].C1COCCO1.COS(=O)(=O)[O-]"
expected:
  first_failing_step: "none"
  rule_broken: none
  explanation: "Correct mechanism from the textbook solution. Every step should pass all deterministic checks; any flag is a false alarm (AC5)."
reference_mechanism: "Same as the steps above (textbook solution to Problem 7.106)."
```
