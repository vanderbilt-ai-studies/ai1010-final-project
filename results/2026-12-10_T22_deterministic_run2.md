# Result: T22, rule-based checks

- **Input case:** `tests/cases/T22.yaml` (SN1 of tert-butyl bromide in water; a hydrogen disappears in the deprotonation)
- **Commit:** `7ea36c2b4d1b4c0cbdeceb409a7ad73ca1330e8f`
- **Run at:** 2026-12-10T17:18:04-06:00
- **Command:** `python -m orgo_checker tests/cases/T22.yaml`
- **Exit code:** 0
- **Expected:** verdict = `fail`, first failing step = `3`, rule = `atom_balance`
- **Actual:** verdict = `fail`, first failing step = `3`, rule = `atom_balance`
- **Result:** MATCH

Checks: scope screen, then atom balance, charge balance, valence, unexpected radicals (all code, no AI).
The case's source is `unconfirmed` (Raphael's course notes, with TA comments (his account); given to the agent 2026-12-10).

## Raw output

```json
{
  "verdict": "fail",
  "first_failing_step": 3,
  "rule_broken": "atom_balance",
  "message": "Atoms are not conserved: step 3 has 1 fewer H than step 2. A mechanism step only moves electrons; no atoms should appear or disappear. Compare the species in step 3 with step 2.",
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
        "atom_balance": "fail",
        "charge_balance": "not_run",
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
id: T22
name: "SN1 of tert-butyl bromide in water; a hydrogen disappears in the deprotonation"
acceptance_criteria: [AC1, AC9]
mechanism_type: SN1
source:
  citation: "Raphael's course notes, with TA comments (his account); given to the agent 2026-12-10"
  status: unconfirmed
notes: "Source: Raphael's own notes, with comments from his TA (Raphael's account, given 2026-12-10). He gave it to the agent on 2026-12-10 in a pasted list of three wrong mechanisms (his numbering T19-T21, renumbered because T19 was taken). Not a textbook problem. The SMILES were written by Claude Code from his step descriptions. Stereochemistry is not checked."
starting_materials: ["CC(C)(C)Br"]
conditions: "H2O"
initial_species: "CC(C)(C)Br.O.O"
steps:
  - n: 1
    arrows: "C-Br bond breaks, electrons go to Br"
    species: "C[C+](C)C.[Br-].O.O"
  - n: 2
    arrows: "lone pair on water O attacks the cation"
    species: "CC(C)(C)[OH2+].[Br-].O"
  - n: 3
    arrows: "O-H bond breaks; no base shown"
    species: "CC(C)(C)O.[Br-].O"   # one H and the + charge are gone
expected:
  first_failing_step: 3
  rule_broken: atom_balance
  explanation: "Step 3 loses a hydrogen (and the positive charge with it): no proton acceptor or released proton is shown. A water molecule should take the proton and become H3O+."
reference_mechanism: "Ionize to the tert-butyl cation, water attacks, a second water removes the proton to give tert-butanol and H3O+."
```
