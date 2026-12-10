# Result: T17, rule-based checks

- **Input case:** `tests/cases/T17.yaml` (Diels-Alder of butadiene and ethylene (out of scope))
- **Commit:** `580fbe11ae05f1d6c49bbc06065cf6877af6064f`
- **Run at:** 2026-12-10T16:27:19-06:00
- **Command:** `python -m orgo_checker tests/cases/T17.yaml`
- **Exit code:** 0
- **Expected:** verdict = `unsure`, first failing step = `none`, rule = `none`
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
