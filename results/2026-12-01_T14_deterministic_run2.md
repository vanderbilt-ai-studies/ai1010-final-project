# Result: T14, deterministic checks

- **Input case:** `tests/cases/T14.yaml` (SN1 of 2-bromo-3-methylbutane in water with the correct hydride shift (control for T13))
- **Commit:** `ee4483b08425001fda4dc8416124924c94c2558a`
- **Run at:** 2026-12-01T16:41:08-06:00
- **Command:** `python -m orgo_checker --checks deterministic tests/cases/T14.yaml`
- **Exit code:** 0
- **Expected:** verdict = `pass`, first failing step = `none`, rule = `none`
- **Actual:** verdict = `pass`, first failing step = `none`, rule = `none`
- **Result:** MATCH

Only the deterministic checks ran. The reasoned (arrow-pushing) check was not included in this run.
The case's source is `unconfirmed` (None. Written by Claude Code (AI) as a deliberate test case; not taken from the textbook.).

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
id: T14
name: "SN1 of 2-bromo-3-methylbutane in water with the correct hydride shift (control for T13)"
acceptance_criteria: [AC5, AC6]
mechanism_type: SN1
source:
  citation: "None. Written by Claude Code (AI) as a deliberate test case; not taken from the textbook."
  status: unconfirmed
notes: "Stereochemistry is NOT checked. Correct counterpart of T13: the shift goes from a secondary to a tertiary cation and must NOT be flagged. T12 is the textbook control; this one pairs directly with T13."
starting_materials: ["CC(Br)C(C)C"]
conditions: "H2O, heat"
initial_species: "CC(Br)C(C)C.O.O"
steps:
  - n: 1
    arrows: "C-Br bond breaks, electrons go to Br; secondary carbocation forms"
    species: "C[CH+]C(C)C.[Br-].O.O"
  - n: 2
    arrows: "1,2-hydride shift: the C-H bond on the neighboring carbon moves to the cationic carbon, giving a tertiary carbocation"
    species: "CC[C+](C)C.[Br-].O.O"
  - n: 3
    arrows: "lone pair on water O attacks the tertiary carbocation"
    species: "CCC(C)(C)[OH2+].[Br-].O"
  - n: 4
    arrows: "a second water removes H from the oxonium O"
    species: "CCC(C)(C)O.[OH3+].[Br-]"
expected:
  first_failing_step: "none"
  rule_broken: none
  explanation: "Correct mechanism; the hydride shift is legitimate and must not be flagged."
reference_mechanism: "Same as the steps above."
```
