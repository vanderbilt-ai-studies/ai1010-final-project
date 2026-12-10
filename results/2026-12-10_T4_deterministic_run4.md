# Result: T4, rule-based checks

- **Input case:** `tests/cases/T4.yaml` (SN2 of bromomethane with hydroxide; transition state drawn as a five-bond carbon intermediate)
- **Commit:** `7ea36c2b4d1b4c0cbdeceb409a7ad73ca1330e8f`
- **Run at:** 2026-12-10T17:18:04-06:00
- **Command:** `python -m orgo_checker tests/cases/T4.yaml`
- **Exit code:** 0
- **Expected:** verdict = `fail`, first failing step = `1`, rule = `valence`
- **Actual:** verdict = `fail`, first failing step = `1`, rule = `valence`
- **Result:** MATCH

Checks: scope screen, then atom balance, charge balance, valence, unexpected radicals (all code, no AI).
The case's source is `confirmed` (Organic Chemistry, 5e (Kortext), Chapter 7, Section 7.3 (The SN2 Mechanism), pp. 335-342).

## Raw output

```json
{
  "verdict": "fail",
  "first_failing_step": 1,
  "rule_broken": "valence",
  "message": "Impossible valence in step 1: a carbon atom with a charge of -1 (bonded to one bromine, three hydrogens and one oxygen) has 5 bonds (counting bonds to H), but it can have at most 3. If a new bond forms to an atom that is already full, another bond to that atom has to break in the same step.",
  "steps_checked": [
    {
      "n": 1,
      "checks": {
        "atom_balance": "pass",
        "charge_balance": "pass",
        "valence": "fail",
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
id: T4
name: "SN2 of bromomethane with hydroxide; transition state drawn as a five-bond carbon intermediate"
acceptance_criteria: [AC3, AC9]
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
    arrows: "lone pair on hydroxide O attacks C; C-Br bond stays"
    species: "O[CH3-]Br"   # carbon with 5 bonds (3 H, O, Br)
  - n: 2
    arrows: "C-Br bond breaks, electrons go to Br"
    species: "CO.[Br-]"
expected:
  first_failing_step: 1
  rule_broken: valence
  explanation: "Step 1 gives carbon five bonds (three H, O, and Br). Atoms and charge both balance, so only the valence check catches it. In SN2, bond forming and bond breaking happen in one concerted step; the five-coordinate species is a transition state, not an intermediate."
reference_mechanism: "One concerted step: HO- attacks CH3 from the back while Br- leaves. Products: CH3OH + Br-."
```
