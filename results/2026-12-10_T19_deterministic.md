# Result: T19, rule-based checks

- **Input case:** `tests/cases/T19.yaml` ([3,3] rearrangement of 3,4-dimethylhexa-1,5-diene (out of scope, no trigger words))
- **Commit:** `ef2cd8930663a12404230c7716253418c5f24717`
- **Run at:** 2026-12-10T16:27:14-06:00
- **Command:** `python -m orgo_checker tests/cases/T19.yaml`
- **Exit code:** 0
- **Expected:** verdict = `unsure`, first failing step = `none`, rule = `none`
- **Actual:** verdict = `pass`, first failing step = `none`, rule = `none`
- **Result:** NOT CAUGHT

NOT CAUGHT means the expected outcome needs chemical reasoning, which this rule-based version does not do (SPEC.md: AC6/AC7 not built, AC8 partly covered).

Checks: scope screen, then atom balance, charge balance, valence, unexpected radicals (all code, no AI).
The case's source is `unconfirmed` (None. Written by Claude Code (AI) as a deliberate test case for issue #7; not taken from the textbook.).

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
id: T19
name: "[3,3] rearrangement of 3,4-dimethylhexa-1,5-diene (out of scope, no trigger words)"
acceptance_criteria: [AC8]
mechanism_type: out_of_scope
source:
  citation: "None. Written by Claude Code (AI) as a deliberate test case for issue #7; not taken from the textbook."
  status: unconfirmed
notes: "Written for issue #7 before any fix, as an out-of-scope case the fix is not tuned on. It is a Cope rearrangement, a pericyclic reaction, which is not in SPEC.md's chemistry coverage. Like T17, the conditions and arrows avoid every word in the keyword screen, and the mechanism is correct and balanced, so the per-step checks pass it. Unlike T17 it is one molecule rearranging (no new ring, no second reactant)."
starting_materials: ["C=CC(C)C(C)C=C"]
conditions: "heat"
initial_species: "C=CC(C)C(C)C=C"
steps:
  - n: 1
    arrows: "three electron pairs move together around a six-carbon chain: the C3-C4 sigma bond breaks, a new C1-C6 sigma bond forms, and both pi bonds shift one position"
    species: "CC=CCCC=CC"
expected:
  verdict: unsure
  first_failing_step: "none"
  rule_broken: none
  explanation: "Out of scope (pericyclic). The tool should say it cannot verify this mechanism type, not pass it."
reference_mechanism: "Concerted [3,3] shift giving octa-2,6-diene."
```
