# Result: T4, deterministic checker

- **Input case:** `tests/cases/T4.yaml` (SN2 of bromomethane with hydroxide; transition state drawn as a five-bond carbon intermediate)
- **Commit:** `606650ed1ab6e5ac2ff200c2a6e3280f0bc6a327`
- **Run at:** 2026-12-01T16:15:12-06:00
- **Command:** `python -m orgo_checker tests/cases/T4.yaml`
- **Exit code:** 0
- **Expected:** first failing step = `1`, rule = `valence`
- **Actual:** first failing step = `1`, rule = `valence`
- **Verdict:** MATCH

Only the deterministic checks ran. The reasoned (arrow-pushing) check is not built.
The case's source is `unconfirmed` (TODO: textbook chapter / problem set (SN2 reactions)).

## Raw output

```json
{
  "verdict": "fail",
  "first_failing_step": 1,
  "rule_broken": "valence",
  "message": "Impossible valence in step 1: O[CH3-]Br has an atom with more bonds than its charge allows (RDKit: Explicit valence for atom # 1 C, 5, is greater than permitted). If a new bond forms to an atom that is already full, another bond to that atom has to break in the same step.",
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
id: T4
name: "SN2 of bromomethane with hydroxide; transition state drawn as a five-bond carbon intermediate"
acceptance_criteria: [AC3, AC9]
mechanism_type: SN2
source:
  citation: "TODO: textbook chapter / problem set (SN2 reactions)"
  status: unconfirmed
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
