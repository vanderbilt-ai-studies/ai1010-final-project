# Evaluation run (SPEC.md criteria E1–E10, issue #5)

- **Commit:** `5f984c6ef7129800b446f1ad4f82181d2b91cc35`
- **Run at:** 2026-12-10T17:30:52-06:00
- **Command:** `python scripts/evaluate.py --record`
- **Standards:** committed in SPEC.md before this run (commit 8c18b95).
- **Raw output:** [`2026-12-10_evaluation_raw.json`](2026-12-10_evaluation_raw.json) (both checker runs per case, timings, and baseline verdicts)

## Criteria

| ID | Criterion | Standard | Result | Meets standard |
|---|---|---|---|---|
| E1 | Locates the first rule-breaking step | 100% of T1–T5, T20–T22 at exact step and rule | 8/8 | PASS |
| E2 | No false alarms on correct mechanisms | 0 false alarms on T6–T12, T14 | 0 false alarms of 8 | PASS |
| E3 | Unsure on out-of-scope chemistry | 100% of T17, T18, T19 return unsure | 3/3 | PASS |
| E4 | Catches balanced-but-wrong chemistry (not built) | 100% of T13, T15, T16 at expected step | 0/3 | **FAIL** |
| E5 | Hint does not give away the answer | no failure message leaks later species or the reference | 0 leaks in 8 failure messages | PASS |
| E6 | Hint names step and rule (code part) | every failure message names step and rule | 8/8 failure messages | PASS |
| E7 | Same input, same verdict | 100% identical output over 2 runs | 22/22 identical | PASS |
| E8 | Fast enough | every case < 2 s | slowest run 0.16 s | PASS |
| E10 | Adds value over the answer-key baseline | locates more of T1–T5, T20–T22 than the baseline, and the baseline misses intermediate-step errors | checker 8/8 vs answer-key 2/8; answer-key passes T4, T5, T20, T21 | PASS |
| E6 (person part) | Hint is clear to a student | Raphael reads each failure message | done by hand, outside this script. 2026-12-01: T1, T2, T3, T5 accepted; T4 reworded ([#6](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/6)). 2026-12-10: T20, T22 accepted; T21 (and T4, same message) reworded to drop SMILES ([#9](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/9), [`docs/hint_review_T20-T22.md`](../docs/hint_review_T20-T22.md)). Re-read if any hint wording changes | PASS: all 8 accepted (T4 and T21 re-read after #9 on 2026-12-10) |
| E9 | No cost or account | $0; fresh clone runs with README commands, no keys | see `2026-12-10_fresh_clone_run4.md` (run by hand from a fresh clone; that file records the result) | PASS (fresh-clone run, not re-run here) |

## Comparison with the baselines, every case

Whole-suite matches: **checker 19/22**, answer-key baseline 10/22, always-pass baseline 8/22.

| Case | Expected | Checker | Answer-key baseline | Always-pass | Checker runs identical | Slowest run (s) |
|---|---|---|---|---|---|---|
| T1 | fail at step 1 (atom_balance) | fail at step 1 (atom_balance) (MATCH) | fail at step 1 (atom_balance) | pass | yes | 0.13 |
| T2 | fail at step 2 (atom_balance) | fail at step 2 (atom_balance) (MATCH) | fail at step 3 (atom_balance) | pass | yes | 0.12 |
| T3 | fail at step 1 (charge_balance) | fail at step 1 (charge_balance) (MATCH) | fail at step 3 (charge_balance) | pass | yes | 0.12 |
| T4 | fail at step 1 (valence) | fail at step 1 (valence) (MATCH) | pass | pass | yes | 0.12 |
| T5 | fail at step 2 (charge_balance) | fail at step 2 (charge_balance) (MATCH) | pass | pass | yes | 0.12 |
| T6 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T7 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T8 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T9 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T10 | pass | pass (MATCH) | pass | pass | yes | 0.11 |
| T11 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T12 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T13 | fail at step 2 (missed_rearrangement) | pass (NOT CAUGHT) | pass | pass | yes | 0.11 |
| T14 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T15 | fail at step 1 (reversed_roles) | pass (NOT CAUGHT) | pass | pass | yes | 0.13 |
| T16 | fail at step 1 (reversed_roles) | pass (NOT CAUGHT) | pass | pass | yes | 0.16 |
| T17 | unsure | unsure (MATCH) | pass | pass | yes | 0.12 |
| T18 | unsure | unsure (MATCH) | fail at step 3 (radical) | pass | yes | 0.11 |
| T19 | unsure | unsure (MATCH) | pass | pass | yes | 0.12 |
| T20 | fail at step 1 (charge_balance) | fail at step 1 (charge_balance) (MATCH) | pass | pass | yes | 0.12 |
| T21 | fail at step 1 (valence) | fail at step 1 (valence) (MATCH) | pass | pass | yes | 0.12 |
| T22 | fail at step 3 (atom_balance) | fail at step 3 (atom_balance) (MATCH) | fail at step 3 (atom_balance) | pass | yes | 0.12 |

## Verdict (written after reading the run above; the standards were fixed beforehand in SPEC.md)

**Compared with the earlier run.** This run comes after [#9](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/9): in his hint review ([`docs/hint_review_T20-T22.md`](../docs/hint_review_T20-T22.md)) Raphael kept the T20 and T22 hints and asked for the SMILES in the T21 hint to be replaced. The valence hint (used by T4 and T21) now names the atom's element, charge and what it is bonded to. Before: `2026-12-10_T21_deterministic.md` and `2026-12-10_T4_deterministic_run3.md` at `82ca004`. After: `2026-12-10_T21_deterministic_run2.md` and `2026-12-10_T4_deterministic_run4.md` at `7ea36c2`, which includes the change (`f8e3839`). Every case gives the same verdict, step and rule as in the run at `13dc2a2` (kept as [`2026-12-10_EVALUATION_at_13dc2a2.md`](2026-12-10_EVALUATION_at_13dc2a2.md)); only the T4 and T21 message text changed.

**Against the standards:** 9 of 10 criteria pass: E1 (8/8), E2, E3, E5, E6, E7, E8, E9 and E10. E6's person part: Raphael re-read the reworded T4 and T21 hints after #9 and accepted them. **E4 fails** (0/3): T13, T15 and T16 balance at every step and need chemical reasoning, which this version does not have ([#8](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/8), left open).

**Against the baselines:** the checker matches 19/22 cases, the answer-key baseline 10/22, always-pass 8/22.
- **Error cases:** the checker locates **8/8** at the right step with the right rule, including all three of Raphael's cases. Comparing only the final answer locates **2/8** (T1, T22) and calls T4, T5, T20 and T21 **correct**, because in those the mistake is in an intermediate step and the final products are right. This is the checker's main value.
- **Out-of-scope cases:** unsure on 3/3; both baselines say "pass".
- **Correct mechanisms:** no false alarms (0/8); here the checker adds nothing over always-pass, as expected.

**How the criteria were weighed:** E2 (no false alarms) and E5 (no answer leak) count most, and both pass. Rule-based checking trades coverage for trust: it is free, needs no key, gives the same answer every time (E7) and is fast (E8), but it cannot judge chemistry (E4). Raphael chose this trade-off (issue #4). The no-charge screen (#7) buys E3 at a stated cost: a polar step drawn with every charge left out, but still balanced, gets "unsure" instead of an error.

**What remains uncertain**
- **The error set is still small (8 cases) and none is graded student work.** T1–T5 were written by the agent and checked by Raphael against the textbook; T20 and T22 come from Raphael's course notes, with comments from his TA (his account); he did not record where T21 came from. All three are `unconfirmed`.
- **The new cases test the same three rules again.** T21 is the same kind of error as T4. They add confidence that the rules work on other substrates, not new coverage.
- **The no-charge screen has only two test cases** (T17, T19), both agent-written.
- **The false-alarm check is narrow** (7 textbook problems from chapters 7–8, plus T14), **the leak grader is a string match**, and **stereochemistry is not checked**.

**Overall:** the rule-based checker meets 9 of its 10 standards. It finds the first step that breaks atom, charge, valence or radical rules, without false alarms or answer leaks, and says unsure on out-of-scope steps. It does this clearly better than checking the final answer against a key (8/8 vs 2/8). It is **not** a full mechanism checker: balanced-but-wrong chemistry (E4) gets through.
