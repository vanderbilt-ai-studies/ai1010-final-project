# Result: T12, deterministic checks

- **Input case:** `tests/cases/T12.yaml` (SN1 of 2-bromo-2,3-dimethylpentane in water with a correct hydride shift)
- **Commit:** `ee4483b08425001fda4dc8416124924c94c2558a`
- **Run at:** 2026-12-01T16:41:08-06:00
- **Command:** `python -m orgo_checker --checks deterministic tests/cases/T12.yaml`
- **Exit code:** 0
- **Expected:** verdict = `pass`, first failing step = `none`, rule = `none`
- **Actual:** verdict = `pass`, first failing step = `none`, rule = `none`
- **Result:** MATCH

Only the deterministic checks ran. The reasoned (arrow-pushing) check was not included in this run.
The case's source is `confirmed` (Organic Chemistry, 5e (Kortext), Chapter 7, Conceptual Checkpoint 7.26 solution, third product).

## Raw output

```json
{
  "verdict": "pass",
  "first_failing_step": null,
  "rule_broken": "none",
  "message": "All 4 steps passed the deterministic checks. Only the deterministic checks ran (atom balance, charge balance, valence, radicals). Whether each arrow makes chemical sense was NOT checked.",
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
    },
    {
      "n": 4,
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
id: T12
name: "SN1 of 2-bromo-2,3-dimethylpentane in water with a correct hydride shift"
acceptance_criteria: [AC5]
mechanism_type: SN1
source:
  citation: "Organic Chemistry, 5e (Kortext), Chapter 7, Conceptual Checkpoint 7.26 solution, third product"
  status: confirmed
notes: "Stereochemistry is NOT checked (the checker compares atoms, charge, valence, and radicals only). Correct rearrangement; the checker must not flag the hydride shift."
starting_materials: ["CC(C)(Br)C(C)CC"]
conditions: "H2O"
initial_species: "CC(C)(Br)C(C)CC.O.O"
steps:
  - n: 1
    arrows: "bromide leaves"
    species: "C[C+](C)C(C)CC.[Br-].O.O"
  - n: 2
    arrows: "hydride shift, new tertiary cation"
    species: "CC[C+](C)C(C)C.[Br-].O.O"
  - n: 3
    arrows: "water attacks the cation"
    species: "CCC(C)([OH2+])C(C)C.[Br-].O"
  - n: 4
    arrows: "deprotonation, rearranged alcohol"
    species: "CCC(C)(O)C(C)C.[OH3+].[Br-]"
expected:
  first_failing_step: "none"
  rule_broken: none
  explanation: "Correct mechanism from the textbook solution. Every step should pass all deterministic checks; any flag is a false alarm (AC5)."
reference_mechanism: "Same as the steps above (textbook, Conceptual Checkpoint 7.26 solution, third product)."
```
