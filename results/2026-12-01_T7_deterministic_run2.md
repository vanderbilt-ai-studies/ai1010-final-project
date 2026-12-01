# Result: T7, deterministic checks

- **Input case:** `tests/cases/T7.yaml` (SN1 hydrolysis of tert-butyl cyclopropyl ether)
- **Commit:** `ee4483b08425001fda4dc8416124924c94c2558a`
- **Run at:** 2026-12-01T16:41:07-06:00
- **Command:** `python -m orgo_checker --checks deterministic tests/cases/T7.yaml`
- **Exit code:** 0
- **Expected:** verdict = `pass`, first failing step = `none`, rule = `none`
- **Actual:** verdict = `pass`, first failing step = `none`, rule = `none`
- **Result:** MATCH

Only the deterministic checks ran. The reasoned (arrow-pushing) check was not included in this run.
The case's source is `confirmed` (Organic Chemistry, 5e (Kortext), Chapter 7, Problem 7.107 part c).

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
id: T7
name: "SN1 hydrolysis of tert-butyl cyclopropyl ether"
acceptance_criteria: [AC5]
mechanism_type: SN1
source:
  citation: "Organic Chemistry, 5e (Kortext), Chapter 7, Problem 7.107 part c"
  status: confirmed
notes: "Stereochemistry is NOT checked (the checker compares atoms, charge, valence, and radicals only)."
starting_materials: ["C1CC1OC(C)(C)C"]
conditions: "H3O+, H2O"
initial_species: "C1CC1OC(C)(C)C.[OH3+].O.O"
steps:
  - n: 1
    arrows: "protonate the ether oxygen"
    species: "C1CC1[OH+]C(C)(C)C.O.O.O"
  - n: 2
    arrows: "cyclopropanol leaves, tert-butyl cation"
    species: "C1CC1O.C[C+](C)C.O.O.O"
  - n: 3
    arrows: "water attacks the cation"
    species: "C1CC1O.CC(C)(C)[OH2+].O.O"
  - n: 4
    arrows: "deprotonation, tert-butanol"
    species: "C1CC1O.CC(C)(C)O.[OH3+].O"
expected:
  first_failing_step: "none"
  rule_broken: none
  explanation: "Correct mechanism from the textbook solution. Every step should pass all deterministic checks; any flag is a false alarm (AC5)."
reference_mechanism: "Same as the steps above (textbook, Problem 7.107 part c)."
```
