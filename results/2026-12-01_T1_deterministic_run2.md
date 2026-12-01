# Result: T1, deterministic checks

- **Input case:** `tests/cases/T1.yaml` (SN2 of bromomethane with hydroxide; product has an extra CH2)
- **Commit:** `ee4483b08425001fda4dc8416124924c94c2558a`
- **Run at:** 2026-12-01T16:41:06-06:00
- **Command:** `python -m orgo_checker --checks deterministic tests/cases/T1.yaml`
- **Exit code:** 0
- **Expected:** verdict = `fail`, first failing step = `1`, rule = `atom_balance`
- **Actual:** verdict = `fail`, first failing step = `1`, rule = `atom_balance`
- **Result:** MATCH

Only the deterministic checks ran. The reasoned (arrow-pushing) check was not included in this run.
The case's source is `unconfirmed` (Organic Chemistry, 5e (Kortext), Chapter 7, Section 7.3 (The SN2 Mechanism)).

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
id: T1
name: "SN2 of bromomethane with hydroxide; product has an extra CH2"
acceptance_criteria: [AC1, AC9]
mechanism_type: SN2
source:
  citation: "Organic Chemistry, 5e (Kortext), Chapter 7, Section 7.3 (The SN2 Mechanism)"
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
