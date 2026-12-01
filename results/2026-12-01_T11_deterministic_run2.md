# Result: T11, deterministic checks

- **Input case:** `tests/cases/T11.yaml` (E1 of 2-bromo-2,3-dimethylpentane in water)
- **Commit:** `ee4483b08425001fda4dc8416124924c94c2558a`
- **Run at:** 2026-12-01T16:41:08-06:00
- **Command:** `python -m orgo_checker --checks deterministic tests/cases/T11.yaml`
- **Exit code:** 0
- **Expected:** verdict = `pass`, first failing step = `none`, rule = `none`
- **Actual:** verdict = `pass`, first failing step = `none`, rule = `none`
- **Result:** MATCH

Only the deterministic checks ran. The reasoned (arrow-pushing) check was not included in this run.
The case's source is `confirmed` (Organic Chemistry, 5e (Kortext), Chapter 7, Conceptual Checkpoint 7.26 solution, first product).

## Raw output

```json
{
  "verdict": "pass",
  "first_failing_step": null,
  "rule_broken": "none",
  "message": "All 2 steps passed the deterministic checks. Only the deterministic checks ran (atom balance, charge balance, valence, radicals). Whether each arrow makes chemical sense was NOT checked.",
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
id: T11
name: "E1 of 2-bromo-2,3-dimethylpentane in water"
acceptance_criteria: [AC5]
mechanism_type: E1
source:
  citation: "Organic Chemistry, 5e (Kortext), Chapter 7, Conceptual Checkpoint 7.26 solution, first product"
  status: confirmed
notes: "Stereochemistry is NOT checked (the checker compares atoms, charge, valence, and radicals only)."
starting_materials: ["CC(C)(Br)C(C)CC"]
conditions: "H2O"
initial_species: "CC(C)(Br)C(C)CC.O"
steps:
  - n: 1
    arrows: "bromide leaves, tertiary carbocation"
    species: "C[C+](C)C(C)CC.[Br-].O"
  - n: 2
    arrows: "water removes the adjacent H, alkene"
    species: "CC(C)=C(C)CC.[OH3+].[Br-]"
expected:
  first_failing_step: "none"
  rule_broken: none
  explanation: "Correct mechanism from the textbook solution. Every step should pass all deterministic checks; any flag is a false alarm (AC5)."
reference_mechanism: "Same as the steps above (textbook, Conceptual Checkpoint 7.26 solution, first product)."
```
