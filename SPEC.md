# SPEC: Orgo Mechanism Checker

Working document. Every revision should link the issue, result, or consult decision that caused it (see Change log).

## User and need

**User:** a student in a first-year organic chemistry course.
**Need:** feedback on *where* a mechanism they worked out goes wrong, not just that it is wrong.
**Success looks like:** the student reads the feedback on their first wrong step, understands the rule they broke, and can fix it without being shown the full answer.

## Intended behavior

1. **Input.** The student provides:
   - starting material(s) and reagents/conditions, as text or SMILES
   - an ordered list of mechanism steps, each with the resulting species (SMILES) and a short description of the arrows (e.g., "lone pair on O attacks carbonyl C")
2. **Scope check, before any step is checked (code).** If the conditions or the student's arrow descriptions name a radical or pericyclic mechanism (for example light/hν, peroxide, AIBN, homolysis, radical, cycloaddition, Diels-Alder), the tool answers **unsure** ("out of scope") and checks no steps. This is a keyword screen, so it only catches mechanisms the student describes in those words. Anything it misses still reaches the per-step checks, where the reasoned check can also answer unsure for out-of-scope chemistry.
3. **Checks, run per step, in order:**
   - **Deterministic (code):** atoms balance, charge balances, no impossible valences, no unexpected radicals.
     - Each step is compared to the **previous** step (step 1 is compared to the starting mixture), not to the starting mixture.
     - The checks run in a fixed order: atom balance, charge balance, valence, unexpected radical. Only the **first** rule that fails is reported at the first failing step.
     - An unexpected radical (an unpaired electron) counts as an error, because all mechanisms in scope are ionic (polar).
   - **Reasoned (AI):** is the arrow pushing sensible for these conditions (nucleophile/electrophile roles, leaving group quality, carbocation stability and rearrangements, proton transfer logic)?
     - Runs only on a step that passed every deterministic check. It calls Claude (Anthropic API, model `claude-opus-5-5`) with the student's starting materials, conditions, earlier steps, and the current step, and nothing else (never the expected answer or a reference mechanism).
     - Returns one of: pass, fail (with a rule: `missed_rearrangement`, `reversed_roles`, `poor_leaving_group`, `unstable_intermediate`, `wrong_proton_transfer`, `wrong_site`, `other`), or unsure (it cannot verify the step, or the reaction type is out of scope).
     - The API key is read only from the `ANTHROPIC_API_KEY` environment variable. If it is missing, or the API call fails, the result is **blocked**, never a pass.
4. **Output.** Stop at the **first** failing step. Say which step, which rule was broken, and a hint toward the fix. Do **not** print the full correct mechanism unless the student asks for it.
5. **If every step passes,** say so and list which checks ran. Do not say the mechanism is "correct" beyond what the checks cover.
6. **If the tool is unsure,** say it is unsure and which part it could not verify.

## Inputs, sources, assumptions, environment

- Input format: typed text and SMILES (drawing input is a stretch goal, not required).
- Chemistry coverage (initial): SN1, SN2, E1, E2, acid/base proton transfer, carbonyl addition, electrophilic addition to alkenes. Anything else is out of scope until added here.
- Assumes the student's starting material and conditions are entered correctly.
- Test problems are adapted from my Organic Chemistry textbook and problem sets. Each case in `tests/` records its source (chapter or problem set), and the reference answer comes from that source.

## Boundaries (what it will not do)

- It does not give a full worked answer by default.
- It does not claim to verify stereochemistry, kinetics, or yields (unless added to this spec with tests).
- It does not read hand-drawn images in the first version.
- It is a study aid and is not a substitute for a professor, TA, or textbook.

## Acceptance criteria

Each criterion is an observable check, linked to cases in `tests/`.

| ID | Criterion | Test cases |
|---|---|---|
| AC1 | Detects an atom-count mismatch at the step where it happens | T1, T2 |
| AC2 | Detects a charge-balance error at the step where it happens | T3 |
| AC3 | Flags an impossible valence (e.g., 5 bonds to carbon) | T4 |
| AC4 | Stops at the **first** wrong step, even if later steps are also wrong | T5 |
| AC5 | Accepts a correct SN2, SN1, E1, E2, or electrophilic-addition-to-alkene mechanism without false alarms | T6 to T12 (T9 is electrophilic addition; T12 is SN1 with a correct hydride shift) |
| AC6 | Flags a missed carbocation rearrangement in an SN1/E1 case | T13 (T14 and T12 are correct-shift controls) |
| AC7 | Flags an arrow from the wrong nucleophile/electrophile (reversed roles) | T15, T16 |
| AC8 | Says "unsure" instead of guessing on out-of-scope input | T17, T18 |
| AC9 | Does not reveal the full correct mechanism unless asked | all failing cases |

Case template (`tests/`): name, source, starting material, conditions, student mechanism steps, expected first-failing step (or "none"), expected rule broken.

## Evaluation (how we judge results)

- A result counts only if its file records: the input, the commit it ran against, and the raw output.
- Score = cases where the tool's verdict matches the expected verdict, reported with the failures listed, not just the pass rate.
- Failed and blocked cases stay in `results/` and are written up in a GitHub issue (what was tried, what happened, what was learned).
- A passing run does not prove the tool is right. Compare against the textbook answer, and spot-check explanations myself.

## Stretch goals (kept visible, not quietly dropped)

- Image input of a hand-drawn mechanism
- Stereochemistry checks
- Competing-pathway reasoning (SN2 vs. E2 given conditions)

## Open questions

- Which chapters/problem sets will `tests/` cases come from, and how much can be reproduced versus paraphrased (cite the source and keep cases short)?
- Best input format for arrows that is still easy for a student to type.
- How reliable is the reasoned check by itself, compared to with deterministic checks first?

## Change log

| Date | Change | Caused by |
|---|---|---|
| 2026-12-01 | Initial draft | Project start |
| 2026-12-01 | Each step is compared to the previous step, not the starting mixture | [#2](https://github.com/raphaelreins07-hash/ai1010-final-project/issues/2): T5 only tests AC4 with previous-step comparison |
| 2026-12-01 | Checks run in a fixed order (atoms, charge, valence, unexpected radical); only the first failing rule at the first failing step is reported | [#2](https://github.com/raphaelreins07-hash/ai1010-final-project/issues/2): T3/T5 break more than one rule in one step |
| 2026-12-01 | An unexpected radical in an ionic mechanism counts as an error | [#2](https://github.com/raphaelreins07-hash/ai1010-final-project/issues/2): T3/T5 encode a forgotten charge as a radical |
| 2026-12-01 | Added electrophilic addition to alkenes to Chemistry coverage | Textbook (Organic Chemistry, 5e) Problem 8.99 is a worked electrophilic-addition mechanism, used as test case T9 |
| 2026-12-01 | AC table, Test cases column only: AC5 now lists T6 to T12; AC6, AC7, AC8 marked "not written yet". Criterion wording unchanged | The textbook-sourced T10 to T12 are correct mechanisms (AC5), so the IDs the draft table had reserved for AC6 to AC8 are now used |
| 2026-12-01 | AC5 wording now includes electrophilic addition to alkenes | T9 (textbook Problem 8.99) is an electrophilic addition listed under AC5, but AC5 only named SN2/SN1/E1/E2; coverage was already widened to include it |
| 2026-12-01 | AC6 to AC8 test cases assigned (T13 to T18) | New AI-written cases; T13 uses 2-bromo-3-methylbutane because on the T12 substrate skipping the shift is not an error (tertiary to tertiary) |
| 2026-12-01 | Specified the reasoned check: runs only after deterministic checks pass; student input only; pass/fail/unsure with a rule list; blocked without an API key | Building the reasoned check for AC6 to AC8 (T13 to T18) |
| 2026-12-01 | Added a code scope check before the per-step checks: radical/pericyclic keywords in conditions or arrows give unsure | [#3](https://github.com/raphaelreins07-hash/ai1010-final-project/issues/3): the radical rule called an out-of-scope radical mechanism (T18) an error instead of unsure (AC8). Raphael chose "scope check first". The keyword list was checked against T1 to T18 and matches only T18, which Claude wrote, so it is not yet tested on independent input |
