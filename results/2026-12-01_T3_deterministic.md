# Result: T3, deterministic checker

- **Input case:** `tests/cases/T3.yaml` (SN1 methanolysis of tert-butyl bromide; bromide drawn without its negative charge)
- **Commit:** `606650ed1ab6e5ac2ff200c2a6e3280f0bc6a327`
- **Run at:** 2026-12-01T16:15:12-06:00
- **Command:** `python -m orgo_checker tests/cases/T3.yaml`
- **Exit code:** 0
- **Expected:** first failing step = `1`, rule = `charge_balance`
- **Actual:** first failing step = `1`, rule = `charge_balance`
- **Verdict:** MATCH

Only the deterministic checks ran. The reasoned (arrow-pushing) check is not built.
The case's source is `unconfirmed` (TODO: textbook chapter / problem set (SN1 solvolysis)).

## Raw output

```json
{
  "verdict": "fail",
  "first_failing_step": 1,
  "rule_broken": "charge_balance",
  "message": "Charge is not conserved: total charge is 0 in the starting mixture but +1 in step 1. Re-check the formal charges on the atoms whose bonds changed in this step (where did the electron pair go?).",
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
id: T3
name: "SN1 methanolysis of tert-butyl bromide; bromide drawn without its negative charge"
acceptance_criteria: [AC2, AC9]
mechanism_type: SN1
source:
  citation: "TODO: textbook chapter / problem set (SN1 solvolysis)"
  status: unconfirmed
starting_materials: ["CC(C)(C)Br"]
conditions: "CH3OH, heat"
initial_species: "CC(C)(C)Br.CO.CO"
steps:
  - n: 1
    arrows: "C-Br bond breaks, electrons go to Br (ionization)"
    species: "C[C+](C)C.[Br].CO.CO"   # student drew neutral Br (radical) instead of Br-
  - n: 2
    arrows: "lone pair on methanol O attacks the carbocation"
    species: "C[OH+]C(C)(C)C.[Br].CO"
  - n: 3
    arrows: "lone pair on a second methanol removes H from the oxonium O"
    species: "COC(C)(C)C.C[OH2+].[Br]"
expected:
  first_failing_step: 1
  rule_broken: charge_balance
  explanation: "Total charge goes from 0 to +1 at step 1. When the C-Br bond breaks heterolytically, both electrons go to Br, so bromine leaves as Br- (charge -1), balancing the +1 carbocation. Atoms are balanced; only charge is wrong."
reference_mechanism: "1) ionization to (CH3)3C+ and Br-; 2) CH3OH adds giving (CH3)3C-O(H)CH3+; 3) CH3OH removes a proton giving (CH3)3COCH3 + CH3OH2+."
```
