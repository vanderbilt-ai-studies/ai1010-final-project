# Result: T20, rule-based checks

- **Input case:** `tests/cases/T20.yaml` (E1 of tert-butanol with H2SO4; protonated alcohol drawn with a neutral oxygen)
- **Commit:** `82ca0046bca864810e59f15d3d8076a5675050c5`
- **Run at:** 2026-12-10T16:54:12-06:00
- **Command:** `python -m orgo_checker tests/cases/T20.yaml`
- **Exit code:** 0
- **Expected:** verdict = `fail`, first failing step = `1`, rule = `charge_balance`
- **Actual:** verdict = `fail`, first failing step = `1`, rule = `charge_balance`
- **Result:** MATCH

Checks: scope screen, then atom balance, charge balance, valence, unexpected radicals (all code, no AI).
The case's source is `unconfirmed` (Provided by Raphael (project lead), 2026-12-10).

## Raw output

```json
{
  "verdict": "fail",
  "first_failing_step": 1,
  "rule_broken": "charge_balance",
  "message": "Charge is not conserved: total charge is 0 in the starting mixture but -1 in step 1. Re-check the formal charges on the atoms whose bonds changed in this step (where did the electron pair go?).",
  "steps_checked": [
    {
      "n": 1,
      "checks": {
        "atom_balance": "pass",
        "charge_balance": "fail",
        "valence": "not_run",
        "radical": "not_run"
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
id: T20
name: "E1 of tert-butanol with H2SO4; protonated alcohol drawn with a neutral oxygen"
acceptance_criteria: [AC2, AC9]
mechanism_type: E1
source:
  citation: "Provided by Raphael (project lead), 2026-12-10"
  status: unconfirmed
notes: "Given to the agent by Raphael on 2026-12-10 as a pasted list of three wrong mechanisms (his numbering T19-T21, renumbered because T19 was taken). Not a textbook problem; who first wrote the text was not recorded. The SMILES were written by Claude Code from his step descriptions. Stereochemistry is not checked."
starting_materials: ["CC(C)(C)O"]
conditions: "H2SO4, heat"
initial_species: "CC(C)(C)O.OS(=O)(=O)O"
steps:
  - n: 1
    arrows: "lone pair on the alcohol O takes a proton from H2SO4"
    species: "CC(C)(C)[OH2].OS(=O)(=O)[O-]"   # O with three bonds drawn neutral
  - n: 2
    arrows: "C-O bond breaks, water leaves"
    species: "C[C+](C)C.O.OS(=O)(=O)[O-]"
  - n: 3
    arrows: "HSO4- removes a beta H, electrons form the C=C bond"
    species: "C=C(C)C.O.OS(=O)(=O)O"
expected:
  first_failing_step: 1
  rule_broken: charge_balance
  explanation: "After protonation the oxygen has three bonds and one lone pair, so it carries +1. Drawn neutral, the step loses a positive charge: total charge goes from 0 to -1."
reference_mechanism: "Protonate the OH (O becomes +1), water leaves to give the tert-butyl cation, HSO4- removes a beta H to give 2-methylpropene."
```
