# Result: T10, deterministic checker

- **Input case:** `tests/cases/T10.yaml` (E2 of tert-butyl bromide with hydroxide (concerted, one step))
- **Commit:** `0b765417d4326aa8f235515a723784571a3e2442`
- **Run at:** 2026-12-01T16:31:28-06:00
- **Command:** `python -m orgo_checker tests/cases/T10.yaml`
- **Exit code:** 0
- **Expected:** first failing step = `none`, rule = `none`
- **Actual:** first failing step = `none`, rule = `none`
- **Verdict:** MATCH

Only the deterministic checks ran. The reasoned (arrow-pushing) check is not built.
The case's source is `confirmed` (Organic Chemistry, 5e (Kortext), Chapter 7, Conceptual Checkpoint 7.8).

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
    "atom_balance",
    "charge_balance",
    "valence",
    "radical"
  ],
  "scope_note": "Only the deterministic checks ran (atom balance, charge balance, valence, radicals). Whether each arrow makes chemical sense was NOT checked."
}
```

## Input case file (as run)

```yaml
id: T10
name: "E2 of tert-butyl bromide with hydroxide (concerted, one step)"
acceptance_criteria: [AC5]
mechanism_type: E2
source:
  citation: "Organic Chemistry, 5e (Kortext), Chapter 7, Conceptual Checkpoint 7.8"
  status: confirmed
notes: "Stereochemistry is NOT checked (the checker compares atoms, charge, valence, and radicals only)."
starting_materials: ["CC(C)(C)Br"]
conditions: "hydroxide (OH-)"
initial_species: "CC(C)(C)Br.[OH-]"
steps:
  - n: 1
    arrows: "hydroxide removes a beta H, C=C forms, bromide leaves (concerted)"
    species: "C=C(C)C.O.[Br-]"
expected:
  first_failing_step: "none"
  rule_broken: none
  explanation: "Correct mechanism from the textbook solution. Every step should pass all deterministic checks; any flag is a false alarm (AC5)."
reference_mechanism: "Same as the step above (textbook, Conceptual Checkpoint 7.8)."
```
