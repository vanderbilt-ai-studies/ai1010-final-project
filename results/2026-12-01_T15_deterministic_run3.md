# Result: T15, rule-based checks

- **Input case:** `tests/cases/T15.yaml` (Acetic acid + hydroxide; student has hydroxide give up its proton to acetic acid (acid/base roles reversed))
- **Commit:** `dbfd6c1ea90f1781aa7d6e94ec5e33e6b968546e`
- **Run at:** 2026-12-01T16:57:29-06:00
- **Command:** `python -m orgo_checker tests/cases/T15.yaml`
- **Exit code:** 0
- **Expected:** verdict = `fail`, first failing step = `1`, rule = `reversed_roles`
- **Actual:** verdict = `pass`, first failing step = `none`, rule = `none`
- **Result:** NOT CAUGHT

NOT CAUGHT means the expected outcome needs chemical reasoning, which this rule-based version does not do (SPEC.md: AC6/AC7 not built, AC8 partly covered).

Checks: scope screen, then atom balance, charge balance, valence, unexpected radicals (all code, no AI).
The case's source is `unconfirmed` (None. Written by Claude Code (AI) as a deliberate test case; not taken from the textbook.).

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
id: T15
name: "Acetic acid + hydroxide; student has hydroxide give up its proton to acetic acid (acid/base roles reversed)"
acceptance_criteria: [AC7, AC9]
mechanism_type: proton_transfer
source:
  citation: "None. Written by Claude Code (AI) as a deliberate test case; not taken from the textbook."
  status: unconfirmed
notes: "Every step is atom- and charge-balanced with valid valences (RDKit accepts O2-), so only the reasoned check can catch it."
starting_materials: ["CC(=O)O"]
conditions: "NaOH, H2O"
initial_species: "CC(=O)O.[OH-]"
steps:
  - n: 1
    arrows: "lone pair on the carbonyl O of acetic acid takes the H from hydroxide; the O-H electrons stay on O"
    species: "CC(O)=[OH+].[O-2]"
expected:
  first_failing_step: 1
  rule_broken: reversed_roles
  explanation: "Hydroxide is the base and acetic acid is the acid. The arrow should start at a hydroxide lone pair and take the acidic O-H proton of acetic acid. The student has the acid acting as the base and hydroxide as the acid."
reference_mechanism: "Hydroxide removes the O-H proton of acetic acid: acetate + water."
```
