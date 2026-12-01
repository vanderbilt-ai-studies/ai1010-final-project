# Result: T2, deterministic checker

- **Input case:** `tests/cases/T2.yaml` (SN1 hydrolysis of tert-butyl bromide; atom error appears at step 2)
- **Commit:** `606650ed1ab6e5ac2ff200c2a6e3280f0bc6a327`
- **Run at:** 2026-12-01T16:15:12-06:00
- **Command:** `python -m orgo_checker tests/cases/T2.yaml`
- **Exit code:** 0
- **Expected:** first failing step = `2`, rule = `atom_balance`
- **Actual:** first failing step = `2`, rule = `atom_balance`
- **Verdict:** MATCH

Only the deterministic checks ran. The reasoned (arrow-pushing) check is not built.
The case's source is `unconfirmed` (TODO: textbook chapter / problem set (SN1 reactions)).

## Raw output

```json
{
  "verdict": "fail",
  "first_failing_step": 2,
  "rule_broken": "atom_balance",
  "message": "Atoms are not conserved: step 2 has 1 more C, 2 more H than step 1. A mechanism step only moves electrons; no atoms should appear or disappear. Compare the species in step 2 with step 1.",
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
        "atom_balance": "fail",
        "charge_balance": "not_run",
        "valence": "not_run",
        "radical": "not_run"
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
id: T2
name: "SN1 hydrolysis of tert-butyl bromide; atom error appears at step 2"
acceptance_criteria: [AC1, AC9]
mechanism_type: SN1
source:
  citation: "TODO: textbook chapter / problem set (SN1 reactions)"
  status: unconfirmed
starting_materials: ["CC(C)(C)Br"]
conditions: "H2O, heat"
initial_species: "CC(C)(C)Br.O.O"
steps:
  - n: 1
    arrows: "C-Br bond breaks, electrons go to Br (ionization)"
    species: "C[C+](C)C.[Br-].O.O"
  - n: 2
    arrows: "lone pair on water O attacks the carbocation"
    species: "CCC(C)(C)[OH2+].[Br-].O"   # student added a CH2 to the skeleton
  - n: 3
    arrows: "lone pair on a second water removes H from the oxonium O; O-H electrons go to O"
    species: "CCC(C)(C)O.[OH3+].[Br-]"   # balanced relative to step 2; the error is only at step 2
expected:
  first_failing_step: 2
  rule_broken: atom_balance
  explanation: "Step 2 adds a CH2 that was not in step 1 (C4 cation + H2O should give a C4 oxonium ion). Step 1 is fine, and step 3 is consistent with step 2, so the error must be reported at step 2."
reference_mechanism: "1) ionization to (CH3)3C+ and Br-; 2) H2O adds to the carbocation giving (CH3)3C-OH2+; 3) H2O removes a proton giving (CH3)3COH + H3O+."
```
