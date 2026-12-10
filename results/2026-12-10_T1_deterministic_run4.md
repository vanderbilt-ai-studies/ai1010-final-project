# Result: T1, rule-based checks

- **Input case:** `tests/cases/T1.yaml` (SN2 of bromomethane with hydroxide; product has an extra CH2)
- **Commit:** `7ea36c2b4d1b4c0cbdeceb409a7ad73ca1330e8f`
- **Run at:** 2026-12-10T17:18:04-06:00
- **Command:** `python -m orgo_checker tests/cases/T1.yaml`
- **Exit code:** 0
- **Expected:** verdict = `fail`, first failing step = `1`, rule = `atom_balance`
- **Actual:** verdict = `fail`, first failing step = `1`, rule = `atom_balance`
- **Result:** MATCH

Checks: scope screen, then atom balance, charge balance, valence, unexpected radicals (all code, no AI).
The case's source is `confirmed` (Organic Chemistry, 5e (Kortext), Chapter 7, Section 7.3 (The SN2 Mechanism), pp. 335-342).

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
  citation: "Organic Chemistry, 5e (Kortext), Chapter 7, Section 7.3 (The SN2 Mechanism), pp. 335-342"
  status: confirmed
notes: "Citation checked: the section title and page range match the publisher's table of contents (Klein & Starkey, Organic Chemistry 5e, Wiley 2025, ISBN 978-1-394-18937-3). The reaction itself was written by Claude Code as a standard example of this section's topic, with a deliberate error. It is not a textbook problem. Confirmed by Raphael on 2026-12-10 against Section 7.3: the correct mechanism matches how the book draws this reaction type, and the student error is wrong per the book and is the first wrong step (docs/textbook_check_T1-T5.md). Page numbers were not recorded."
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
