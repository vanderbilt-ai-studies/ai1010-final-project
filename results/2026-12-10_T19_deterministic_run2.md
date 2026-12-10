# Result: T19, rule-based checks

- **Input case:** `tests/cases/T19.yaml` ([3,3] rearrangement of 3,4-dimethylhexa-1,5-diene (out of scope, no trigger words))
- **Commit:** `089fc8c1c3eb721090858348f84acbcc1174e6b9`
- **Run at:** 2026-12-10T16:28:11-06:00
- **Command:** `python -m orgo_checker tests/cases/T19.yaml`
- **Exit code:** 0
- **Expected:** verdict = `unsure`, first failing step = `none`, rule = `none`
- **Actual:** verdict = `unsure`, first failing step = `none`, rule = `none`
- **Result:** MATCH

Checks: scope screen, then atom balance, charge balance, valence, unexpected radicals (all code, no AI).
The case's source is `unconfirmed` (None. Written by Claude Code (AI) as a deliberate test case for issue #7; not taken from the textbook.).

## Raw output

```json
{
  "verdict": "unsure",
  "first_failing_step": null,
  "rule_broken": null,
  "message": "Unsure: in step 1 the molecules change, but no atom carries a charge before or after it, so no polar (ionic) step happened. That usually means a pericyclic or radical step, which this checker does not cover (SN1, SN2, E1, E2, acid/base proton transfer, carbonyl addition, electrophilic addition to alkenes). If your mechanism is polar, check whether you left out the charges. No steps were checked.",
  "steps_checked": [],
  "checks_run": [
    "scope"
  ],
  "scope": {
    "status": "out_of_scope",
    "kind": "no_charge",
    "step": 1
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
