# Result: T17, rule-based checks

- **Input case:** `tests/cases/T17.yaml` (Diels-Alder of butadiene and ethylene (out of scope))
- **Commit:** `82ca0046bca864810e59f15d3d8076a5675050c5`
- **Run at:** 2026-12-10T16:54:12-06:00
- **Command:** `python -m orgo_checker tests/cases/T17.yaml`
- **Exit code:** 0
- **Expected:** verdict = `unsure`, first failing step = `none`, rule = `none`
- **Actual:** verdict = `unsure`, first failing step = `none`, rule = `none`
- **Result:** MATCH

Checks: scope screen, then atom balance, charge balance, valence, unexpected radicals (all code, no AI).
The case's source is `unconfirmed` (None. Written by Claude Code (AI) as a deliberate test case; not taken from the textbook.).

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
id: T17
name: "Diels-Alder of butadiene and ethylene (out of scope)"
acceptance_criteria: [AC8]
mechanism_type: out_of_scope
source:
  citation: "None. Written by Claude Code (AI) as a deliberate test case; not taken from the textbook."
  status: unconfirmed
notes: "Pericyclic reactions are not in SPEC.md's chemistry coverage. The mechanism shown is actually correct, but the tool must say unsure rather than pass or fail it. All species are closed-shell and balanced, so the deterministic checks pass."
starting_materials: ["C=CC=C", "C=C"]
conditions: "heat"
initial_species: "C=CC=C.C=C"
steps:
  - n: 1
    arrows: "three pi bonds shift at once in a ring: two new C-C sigma bonds and one new C=C pi bond form"
    species: "C1=CCCCC1"
expected:
  verdict: unsure
  first_failing_step: "none"
  rule_broken: none
  explanation: "Out of scope (pericyclic). The tool should say it cannot verify this mechanism type."
reference_mechanism: "Concerted [4+2] cycloaddition giving cyclohexene."
```
