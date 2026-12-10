# Result: T16, rule-based checks

- **Input case:** `tests/cases/T16.yaml` (SN2 of bromomethane with methoxide; arrow drawn from the electrophile to the nucleophile)
- **Commit:** `82ca0046bca864810e59f15d3d8076a5675050c5`
- **Run at:** 2026-12-10T16:54:12-06:00
- **Command:** `python -m orgo_checker tests/cases/T16.yaml`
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
id: T16
name: "SN2 of bromomethane with methoxide; arrow drawn from the electrophile to the nucleophile"
acceptance_criteria: [AC7, AC9]
mechanism_type: SN2
source:
  citation: "None. Written by Claude Code (AI) as a deliberate test case; not taken from the textbook."
  status: unconfirmed
notes: "Stereochemistry is NOT checked. The species are the same as in the correct mechanism; only the arrow description is reversed, so only the reasoned check (which reads the arrows) can catch it."
starting_materials: ["CBr"]
conditions: "NaOCH3, CH3OH"
initial_species: "CBr.C[O-]"
steps:
  - n: 1
    arrows: "the electrons of the C-Br bond attack the O of methoxide, forming the C-O bond; Br leaves"
    species: "COC.[Br-]"
expected:
  first_failing_step: 1
  rule_broken: reversed_roles
  explanation: "Methoxide is the nucleophile and the CH3 carbon is the electrophile. The arrow must start at a lone pair on the methoxide O and point to the carbon; a second arrow moves the C-Br electrons onto Br. The student's arrow starts at the electrophile."
reference_mechanism: "One concerted step: CH3O- attacks CH3 from the back while Br- leaves: CH3OCH3 + Br-."
```
