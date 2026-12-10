# Hint review for T20–T22 (criterion E6, person part)

- **Reviewer:** Raphael Reins (project lead)
- **Date:** 2026-12-10
- **What was read:** the failure message the checker gives for T20, T21 and T22 at commit `4ca9a39` (the same messages are in `results/2026-12-10_T20_deterministic.md`, `_T21_` and `_T22_`, recorded at `82ca004`).
- **Standard (SPEC E6, person part):** a student can tell from the message where to look and what rule broke, without being given the answer.
- **Earlier review:** the hints for T1–T5 were read on 2026-12-01; T4's was reworded ([#6](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/6)).

## Messages read

| Case | Message |
|---|---|
| T20 | Charge is not conserved: total charge is 0 in the starting mixture but -1 in step 1. Re-check the formal charges on the atoms whose bonds changed in this step (where did the electron pair go?). |
| T21 | Impossible valence in step 1: in CCC[CH2-](O)Br, a carbon atom with a charge of -1 has 5 bonds (counting bonds to H), but it can have at most 3. If a new bond forms to an atom that is already full, another bond to that atom has to break in the same step. |
| T22 | Atoms are not conserved: step 3 has 1 fewer H than step 2. A mechanism step only moves electrons; no atoms should appear or disappear. Compare the species in step 3 with step 2. |

## My review (as I wrote it)

- T20: Clear and helpful. It directs the student toward checking formal charges without revealing the exact answer.
- T21: Chemically correct, but the SMILES notation might confuse students unfamiliar with it. The second sentence is particularly helpful because it reminds students that bond formation and bond breaking can occur simultaneously.
- T22: Clear and easy to understand. It encourages the student to identify the missing hydrogen independently without revealing the corrected mechanism.

Overall, I would keep all three hints, but simplify the SMILES notation in T21 or provide a more accessible structural representation.

## Outcome

T20 and T22 accepted as they are. T21: the valence message is changed to describe the atom in words instead of showing the SMILES; see the issue linked from the SPEC Change log.

## Re-read after #9 (2026-12-10)

I read the reworded valence hints for T4 and T21 (atom described in words, no SMILES; `results/2026-12-10_T4_deterministic_run4.md`, `results/2026-12-10_T21_deterministic_run2.md`) and accepted both.
