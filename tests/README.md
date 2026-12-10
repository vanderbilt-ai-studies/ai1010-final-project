# Test cases

Each case is one YAML file in `tests/cases/`, following the case template in `SPEC.md`:
name, source, starting material, conditions, student mechanism steps, expected first-failing step (or "none"), expected rule broken.

## Format

```yaml
id: T1
name: short description
acceptance_criteria: [AC1]          # SPEC.md criteria this case checks
mechanism_type: SN2                 # SN1, SN2, E1, E2, proton_transfer, carbonyl_addition, electrophilic_addition,
                                    # or out_of_scope (AC8 cases)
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
  verdict: fail                     # optional: pass | fail | unsure (default: fail if a step is given, else pass)
  rule_broken: atom_balance         # deterministic: atom_balance | charge_balance | valence | radical
                                    # needs reasoning (not built in this version): missed_rearrangement | reversed_roles | poor_leaving_group |
                                    #   unstable_intermediate | wrong_proton_transfer | wrong_site | other
                                    # or none
  explanation: "..."                # what a correct hint should point at (not the full answer)
reference_mechanism: "..."          # the correct mechanism, for graders only (AC9: never shown unasked)
```

Each step lists the **whole** mixture after that step, so atom and charge balance are checked between consecutive steps (step 1 against `initial_species`).

## Sources

Textbook: *Organic Chemistry*, 5e (read on Kortext).

- **T1 to T5** (wrong mechanisms, AC1 to AC4): standard first-semester reactions drafted by Claude Code with deliberate errors inserted. They cite the textbook section only (7.3 or 7.9). Raphael checked them against those sections on 2026-12-10, so they are `confirmed` (docs/textbook_check_T1-T5.md).
- **T6 to T12** (correct mechanisms, AC5): taken by Raphael from specific textbook problems and solutions (cited in each file) and `confirmed`. Expected result for each is no failing step.
- **T13 to T18** (AC6 to AC8): written by Claude Code as deliberate test cases, **not** from the textbook, and `unconfirmed`. T13 (missed hydride shift), T15 and T16 (reversed roles) need chemical reasoning, which this rule-based version does not do, so they are kept as documented known gaps with their expected results unchanged. T14 is T13's correct control. T17 and T18 are out of scope and expect `unsure`; the keyword scope screen catches T18 but not T17.
- **T20 to T22** (AC1–AC3): wrong mechanisms supplied by Raphael on 2026-12-10. T20 and T22 come from his course notes, with comments from his TA (his account); he did not say where T21 came from. Claude Code wrote the SMILES from his step descriptions. `unconfirmed`.
- **T19** (AC8): written by Claude Code for issue #7, before the fix, as an out-of-scope [3,3] rearrangement that doesn't name itself; `unconfirmed`.

## Running

```bash
.venv/bin/python -m pytest              # unit tests
.venv/bin/python scripts/run_all.py     # every T-case: expected vs actual
```

- `test_case_files.py` checks that each case file is complete and that its SMILES parse.
- `test_deterministic.py` unit-tests each rule on small hand-made inputs; `test_scope.py` tests the scope screen; `test_runner.py` tests how results are labelled.
- The T-cases themselves are run with `scripts/run_all.py` (`--record` writes the raw output to `results/` and `results/SUMMARY.md`). They are not asserted in pytest, so a case that doesn't match shows up as a recorded MISMATCH or NOT CAUGHT, not a silently edited test.
