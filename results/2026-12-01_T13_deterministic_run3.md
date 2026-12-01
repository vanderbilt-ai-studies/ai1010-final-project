# Result: T13, rule-based checks

- **Input case:** `tests/cases/T13.yaml` (SN1 of 2-bromo-3-methylbutane in water; student skips the hydride shift to the tertiary cation)
- **Commit:** `dbfd6c1ea90f1781aa7d6e94ec5e33e6b968546e`
- **Run at:** 2026-12-01T16:57:29-06:00
- **Command:** `python -m orgo_checker tests/cases/T13.yaml`
- **Exit code:** 0
- **Expected:** verdict = `fail`, first failing step = `2`, rule = `missed_rearrangement`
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
  "message": "All 3 steps passed the deterministic checks. Only the deterministic checks ran (atom balance, charge balance, valence, radicals). Whether each arrow makes chemical sense was NOT checked.",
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
id: T13
name: "SN1 of 2-bromo-3-methylbutane in water; student skips the hydride shift to the tertiary cation"
acceptance_criteria: [AC6, AC9]
mechanism_type: SN1
source:
  citation: "None. Written by Claude Code (AI) as a deliberate test case; not taken from the textbook."
  status: unconfirmed
notes: "Stereochemistry is NOT checked. Not built on the T12 substrate (2-bromo-2,3-dimethylpentane) as first requested: there the cation is already tertiary and the shift gives another tertiary cation, so skipping it is not an error (T11 is the textbook's own no-shift product from that cation). Here the first cation is secondary and a 1,2-hydride shift gives a tertiary one. Every step is atom- and charge-balanced with valid valences, so only the reasoned check can catch it."
starting_materials: ["CC(Br)C(C)C"]
conditions: "H2O, heat"
initial_species: "CC(Br)C(C)C.O.O"
steps:
  - n: 1
    arrows: "C-Br bond breaks, electrons go to Br; secondary carbocation forms"
    species: "C[CH+]C(C)C.[Br-].O.O"
  - n: 2
    arrows: "lone pair on water O attacks the secondary carbocation"
    species: "CC([OH2+])C(C)C.[Br-].O"
  - n: 3
    arrows: "a second water removes H from the oxonium O"
    species: "CC(O)C(C)C.[OH3+].[Br-]"
expected:
  first_failing_step: 2
  rule_broken: missed_rearrangement
  explanation: "After step 1 the cation is secondary, next to a carbon bearing an H and two methyls. A 1,2-hydride shift gives a more stable tertiary cation, which should happen before water attacks. The hint should point at carbocation stability, not give the product."
reference_mechanism: "1) ionization to the secondary cation; 2) 1,2-hydride shift to the tertiary cation (CH3)2C+-CH2CH3; 3) water attacks; 4) deprotonation gives 2-methyl-2-butanol."
```
