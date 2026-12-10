# Result: T2, rule-based checks

- **Input case:** `tests/cases/T2.yaml` (SN1 hydrolysis of tert-butyl bromide; atom error appears at step 2)
- **Commit:** `7ea36c2b4d1b4c0cbdeceb409a7ad73ca1330e8f`
- **Run at:** 2026-12-10T17:18:04-06:00
- **Command:** `python -m orgo_checker tests/cases/T2.yaml`
- **Exit code:** 0
- **Expected:** verdict = `fail`, first failing step = `2`, rule = `atom_balance`
- **Actual:** verdict = `fail`, first failing step = `2`, rule = `atom_balance`
- **Result:** MATCH

Checks: scope screen, then atom balance, charge balance, valence, unexpected radicals (all code, no AI).
The case's source is `confirmed` (Organic Chemistry, 5e (Kortext), Chapter 7, Section 7.9 (Unimolecular Reactions: SN1 and E1), pp. 361-370).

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
id: T2
name: "SN1 hydrolysis of tert-butyl bromide; atom error appears at step 2"
acceptance_criteria: [AC1, AC9]
mechanism_type: SN1
source:
  citation: "Organic Chemistry, 5e (Kortext), Chapter 7, Section 7.9 (Unimolecular Reactions: SN1 and E1), pp. 361-370"
  status: confirmed
notes: "Citation checked: the section title and page range match the publisher's table of contents (Klein & Starkey, Organic Chemistry 5e, Wiley 2025, ISBN 978-1-394-18937-3). The reaction itself was written by Claude Code as a standard example of this section's topic, with a deliberate error. It is not a textbook problem. Confirmed by Raphael on 2026-12-10 against Section 7.9: the correct mechanism matches how the book draws this reaction type, and the student error is wrong per the book and is the first wrong step (docs/textbook_check_T1-T5.md). Page numbers were not recorded."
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
