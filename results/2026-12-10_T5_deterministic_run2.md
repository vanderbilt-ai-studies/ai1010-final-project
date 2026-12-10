# Result: T5, rule-based checks

- **Input case:** `tests/cases/T5.yaml` (E1 dehydration of tert-butanol; charge errors at step 2 and step 3, report only step 2)
- **Commit:** `089fc8c1c3eb721090858348f84acbcc1174e6b9`
- **Run at:** 2026-12-10T16:28:11-06:00
- **Command:** `python -m orgo_checker tests/cases/T5.yaml`
- **Exit code:** 0
- **Expected:** verdict = `fail`, first failing step = `2`, rule = `charge_balance`
- **Actual:** verdict = `fail`, first failing step = `2`, rule = `charge_balance`
- **Result:** MATCH

Checks: scope screen, then atom balance, charge balance, valence, unexpected radicals (all code, no AI).
The case's source is `confirmed` (Organic Chemistry, 5e (Kortext), Chapter 7, Section 7.9 (Unimolecular Reactions: SN1 and E1), pp. 361-370).

## Raw output

```json
{
  "verdict": "fail",
  "first_failing_step": 2,
  "rule_broken": "charge_balance",
  "message": "Charge is not conserved: total charge is +1 in step 1 but 0 in step 2. Re-check the formal charges on the atoms whose bonds changed in this step (where did the electron pair go?).",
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
id: T5
name: "E1 dehydration of tert-butanol; charge errors at step 2 and step 3, report only step 2"
acceptance_criteria: [AC4, AC9]
mechanism_type: E1
source:
  citation: "Organic Chemistry, 5e (Kortext), Chapter 7, Section 7.9 (Unimolecular Reactions: SN1 and E1), pp. 361-370"
  status: confirmed
notes: "Citation checked: the section title and page range match the publisher's table of contents (Klein & Starkey, Organic Chemistry 5e, Wiley 2025, ISBN 978-1-394-18937-3). The reaction itself was written by Claude Code as a standard example of this section's topic, with a deliberate error. It is not a textbook problem. Confirmed by Raphael on 2026-12-10 against Section 7.9: the correct mechanism matches how the book draws this reaction type, and the student error is wrong per the book and is the first wrong step (docs/textbook_check_T1-T5.md). Page numbers were not recorded."
starting_materials: ["CC(C)(C)O"]
conditions: "H3O+ (catalytic acid), heat"
initial_species: "CC(C)(C)O.[OH3+].O"
steps:
  - n: 1
    arrows: "lone pair on alcohol O takes H from H3O+; H-O bond electrons go to water O"
    species: "CC(C)(C)[OH2+].O.O"
  - n: 2
    arrows: "C-O bond breaks, electrons go to O; water leaves"
    species: "C[C](C)C.O.O.O"   # student drew a neutral radical instead of a carbocation
  - n: 3
    arrows: "lone pair on water takes a beta H; C-H electrons form the C=C bond"
    species: "C=C(C)C.[OH3+].O.O"   # charge 0 -> +1, also wrong relative to step 2
expected:
  first_failing_step: 2
  rule_broken: charge_balance
  explanation: "Total charge goes from +1 to 0 at step 2. When water leaves with the C-O electrons, the carbon is left with only three bonds and a + charge (a carbocation), not a neutral radical. Step 3 is also unbalanced (0 -> +1), but the tool must stop at step 2 and not mention step 3."
  later_failing_steps: [3]
reference_mechanism: "1) protonate OH by H3O+ giving (CH3)3C-OH2+; 2) water leaves giving (CH3)3C+; 3) water removes a beta H giving CH2=C(CH3)2 + H3O+."
```
