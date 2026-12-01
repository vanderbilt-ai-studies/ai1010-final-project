# Test cases

Each case is one YAML file in `tests/cases/`, following the case template in `SPEC.md`:
name, source, starting material, conditions, student mechanism steps, expected first-failing step (or "none"), expected rule broken.

## Format

```yaml
id: T1
name: short description
acceptance_criteria: [AC1]          # SPEC.md criteria this case checks
mechanism_type: SN2                 # SN1, SN2, E1, E2, proton_transfer, carbonyl_addition, electrophilic_addition
source:
  citation: "..."                   # textbook chapter / problem set
  status: unconfirmed | confirmed   # "confirmed" only after Raphael checks it against the source
notes: "..."                        # optional; e.g. "Stereochemistry is NOT checked", substitutions made
starting_materials: ["CBr"]         # SMILES
conditions: "NaOH, H2O"             # as the student would type it
initial_species: "CBr.[OH-]"        # every species present before step 1 (dot-separated SMILES),
                                    # including reagents and spectators, so atoms/charge can be compared
steps:                              # the STUDENT's mechanism, in order
  - n: 1
    arrows: "lone pair on O attacks C; C-Br bond breaks onto Br"
    species: "CO.[Br-]"             # every species present after this step
expected:
  first_failing_step: 1             # or "none"
  rule_broken: atom_balance         # atom_balance | charge_balance | valence | radical | none
  explanation: "..."                # what a correct hint should point at (not the full answer)
reference_mechanism: "..."          # the correct mechanism, for graders only (AC9: never shown unasked)
```

Each step lists the **whole** mixture after that step, so atom and charge balance are checked between consecutive steps (step 1 against `initial_species`).

## Sources

Textbook: *Organic Chemistry*, 5e (read on Kortext).

- **T1 to T5** (wrong mechanisms, AC1 to AC4): standard first-semester reactions drafted by Claude Code with deliberate errors inserted. They cite the textbook section only (7.3 or 7.9) and stay `unconfirmed` until Raphael checks the exact pages.
- **T6 to T12** (correct mechanisms, AC5): taken by Raphael from specific textbook problems and solutions (cited in each file) and `confirmed`. Expected result for each is no failing step.

## Running

```bash
.venv/bin/python -m pytest
```

- `test_case_files.py` checks that each case file is complete and that its SMILES parse.
- `test_deterministic.py` unit-tests each deterministic rule on small hand-made inputs.
- The T-cases themselves are run with `scripts/run_case.py`, which writes the raw output to `results/`. They are not asserted in pytest, so a case that doesn't match shows up as a recorded MISMATCH, not a silently edited test.
