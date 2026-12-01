# Result: T9, deterministic checks

- **Input case:** `tests/cases/T9.yaml` (Electrophilic addition of HBr to 3-bromocyclopentene via a bromonium ion)
- **Commit:** `ee4483b08425001fda4dc8416124924c94c2558a`
- **Run at:** 2026-12-01T16:41:07-06:00
- **Command:** `python -m orgo_checker --checks deterministic tests/cases/T9.yaml`
- **Exit code:** 0
- **Expected:** verdict = `pass`, first failing step = `none`, rule = `none`
- **Actual:** verdict = `pass`, first failing step = `none`, rule = `none`
- **Result:** MATCH

Only the deterministic checks ran. The reasoned (arrow-pushing) check was not included in this run.
The case's source is `confirmed` (Organic Chemistry, 5e (Kortext), Chapter 8, Problem 8.99 and its solution).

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
id: T9
name: "Electrophilic addition of HBr to 3-bromocyclopentene via a bromonium ion"
acceptance_criteria: [AC5]
mechanism_type: electrophilic_addition
source:
  citation: "Organic Chemistry, 5e (Kortext), Chapter 8, Problem 8.99 and its solution"
  status: confirmed
notes: "Stereochemistry is NOT checked (the checker compares atoms, charge, valence, and radicals only). The back-side attack in step 3 sets the trans product, which this checker cannot see."
starting_materials: ["BrC1C=CCC1"]
conditions: "HBr"
initial_species: "BrC1C=CCC1.Br"
steps:
  - n: 1
    arrows: "pi bond takes H from HBr, carbocation forms"
    species: "BrC1[CH+]CCC1.[Br-]"
  - n: 2
    arrows: "Br lone pair attacks the cation, bromonium ion"
    species: "C1CC2[Br+]C2C1.[Br-]"
  - n: 3
    arrows: "bromide attacks from the back side"
    species: "BrC1CCCC1Br"
expected:
  first_failing_step: "none"
  rule_broken: none
  explanation: "Correct mechanism from the textbook solution. Every step should pass all deterministic checks; any flag is a false alarm (AC5)."
reference_mechanism: "Same as the steps above (textbook solution to Problem 8.99)."
```
