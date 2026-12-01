# Result: T1, deterministic checker

- **Input case:** `tests/cases/T1.yaml` (SN2 of bromomethane with hydroxide; product has an extra CH2)
- **Commit:** `606650ed1ab6e5ac2ff200c2a6e3280f0bc6a327`
- **Run at:** 2026-12-01T16:15:12-06:00
- **Command:** `python -m orgo_checker tests/cases/T1.yaml`
- **Exit code:** 0
- **Expected:** first failing step = `1`, rule = `atom_balance`
- **Actual:** first failing step = `1`, rule = `atom_balance`
- **Verdict:** MATCH

Only the deterministic checks ran. The reasoned (arrow-pushing) check is not built.
The case's source is `unconfirmed` (TODO: textbook chapter / problem set (SN2 reactions)).

## Raw output

```json
{
  "verdict": "fail",
  "first_failing_step": 1,
  "rule_broken": "atom_balance",
  "message": "Atoms are not conserved: step 1 has 1 more C, 2 more H than the starting mixture. A mechanism step only moves electrons; no atoms should appear or disappear. Compare the species in step 1 with the starting mixture.",
  "steps_checked": [
    {
      "n": 1,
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
id: T1
name: "SN2 of bromomethane with hydroxide; product has an extra CH2"
acceptance_criteria: [AC1, AC9]
mechanism_type: SN2
source:
  citation: "TODO: textbook chapter / problem set (SN2 reactions)"
  status: unconfirmed
starting_materials: ["CBr"]
conditions: "NaOH, H2O"
initial_species: "CBr.[OH-]"
steps:
  - n: 1
    arrows: "lone pair on hydroxide O attacks the C bearing Br (backside); C-Br bond electrons go to Br"
    species: "CCO.[Br-]"   # student wrote ethanol instead of methanol
expected:
  first_failing_step: 1
  rule_broken: atom_balance
  explanation: "Product has one more C and two more H than the reactants (C2H6O vs CH4O). The carbon skeleton of the substrate should not change in an SN2 step."
reference_mechanism: "One concerted step: HO- attacks CH3 from the back, Br- leaves. Products: CH3OH + Br-."
```
