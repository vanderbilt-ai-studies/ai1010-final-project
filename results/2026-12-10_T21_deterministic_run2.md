# Result: T21, rule-based checks

- **Input case:** `tests/cases/T21.yaml` (SN2 of 1-bromobutane with hydroxide; C-O bond forms before C-Br breaks)
- **Commit:** `7ea36c2b4d1b4c0cbdeceb409a7ad73ca1330e8f`
- **Run at:** 2026-12-10T17:18:04-06:00
- **Command:** `python -m orgo_checker tests/cases/T21.yaml`
- **Exit code:** 0
- **Expected:** verdict = `fail`, first failing step = `1`, rule = `valence`
- **Actual:** verdict = `fail`, first failing step = `1`, rule = `valence`
- **Result:** MATCH

Checks: scope screen, then atom balance, charge balance, valence, unexpected radicals (all code, no AI).
The case's source is `unconfirmed` (Provided by Raphael (project lead), 2026-12-10).

## Raw output

```json
{
  "verdict": "fail",
  "first_failing_step": 1,
  "rule_broken": "valence",
  "message": "Impossible valence in step 1: a carbon atom with a charge of -1 (bonded to one bromine, one carbon, two hydrogens and one oxygen) has 5 bonds (counting bonds to H), but it can have at most 3. If a new bond forms to an atom that is already full, another bond to that atom has to break in the same step.",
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
id: T21
name: "SN2 of 1-bromobutane with hydroxide; C-O bond forms before C-Br breaks"
acceptance_criteria: [AC3, AC9]
mechanism_type: SN2
source:
  citation: "Provided by Raphael (project lead), 2026-12-10"
  status: unconfirmed
notes: "Given to the agent by Raphael on 2026-12-10 in a pasted list of three wrong mechanisms (his numbering T19-T21, renumbered because T19 was taken). Unlike T20 and T22, he did not say where this one came from. Not a textbook problem. The SMILES were written by Claude Code from his step descriptions. Same kind of error as T4, on a different substrate. Stereochemistry is not checked."
starting_materials: ["CCCCBr"]
conditions: "NaOH"
initial_species: "CCCCBr.[OH-]"
steps:
  - n: 1
    arrows: "lone pair on hydroxide O attacks the C bonded to Br; C-Br bond stays"
    species: "CCC[CH2-](O)Br"   # carbon with 5 bonds (C, 2 H, O, Br)
  - n: 2
    arrows: "C-Br bond breaks, electrons go to Br"
    species: "CCCCO.[Br-]"
expected:
  first_failing_step: 1
  rule_broken: valence
  explanation: "Step 1 gives the attacked carbon five bonds. SN2 is concerted: the C-O bond forms while the C-Br bond breaks."
reference_mechanism: "One concerted step: HO- attacks the CH2 from the back while Br- leaves. Products: butan-1-ol + Br-."
```
