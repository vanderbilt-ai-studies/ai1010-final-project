# Evaluation run (SPEC.md criteria E1–E10, issue #5)

- **Commit:** `124d4dd5bf4643767fd3230e7fe45008093d962e`
- **Run at:** 2026-12-10T16:28:14-06:00
- **Command:** `python scripts/evaluate.py --record`
- **Standards:** committed in SPEC.md before this run (commit 8c18b95).
- **Raw output:** [`2026-12-10_evaluation_raw_at_124d4dd.json`](2026-12-10_evaluation_raw_at_124d4dd.json) (both checker runs per case, timings, and baseline verdicts)

## Criteria

| ID | Criterion | Standard | Result | Meets standard |
|---|---|---|---|---|
| E1 | Locates the first rule-breaking step | 100% of T1–T5 at exact step and rule | 5/5 | PASS |
| E2 | No false alarms on correct mechanisms | 0 false alarms on T6–T12, T14 | 0 false alarms of 8 | PASS |
| E3 | Unsure on out-of-scope chemistry | 100% of T17, T18, T19 return unsure | 3/3 | PASS |
| E4 | Catches balanced-but-wrong chemistry (not built) | 100% of T13, T15, T16 at expected step | 0/3 | **FAIL** |
| E5 | Hint does not give away the answer | no failure message leaks later species or the reference | 0 leaks in 5 failure messages | PASS |
| E6 | Hint names step and rule (code part) | every failure message names step and rule | 5/5 failure messages | PASS |
| E7 | Same input, same verdict | 100% identical output over 2 runs | 19/19 identical | PASS |
| E8 | Fast enough | every case < 2 s | slowest run 0.12 s | PASS |
| E10 | Adds value over the answer-key baseline | locates more of T1–T5 than the baseline, and the baseline misses intermediate-step errors | checker 5/5 vs answer-key 1/5; answer-key passes T4, T5 | PASS |
| E6 (person part) | Hint is clear to a student | Raphael reads each failure message | done by hand on 2026-12-01, outside this script: T1, T2, T3, T5 accepted; T4 reworded ([#6](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/6), [`2026-12-01_T4_deterministic_run4.md`](2026-12-01_T4_deterministic_run4.md)). Re-read if any hint wording changes | PASS (person check, not re-run here) |
| E9 | No cost or account | $0; fresh clone runs with README commands, no keys | see `2026-12-10_fresh_clone_run2.md` (row updated by hand after this run to point to the newest fresh-clone record) | see file |

## Comparison with the baselines, every case

Whole-suite matches: **checker 16/19**, answer-key baseline 9/19, always-pass baseline 8/19.

| Case | Expected | Checker | Answer-key baseline | Always-pass | Checker runs identical | Slowest run (s) |
|---|---|---|---|---|---|---|
| T1 | fail at step 1 (atom_balance) | fail at step 1 (atom_balance) (MATCH) | fail at step 1 (atom_balance) | pass | yes | 0.12 |
| T2 | fail at step 2 (atom_balance) | fail at step 2 (atom_balance) (MATCH) | fail at step 3 (atom_balance) | pass | yes | 0.12 |
| T3 | fail at step 1 (charge_balance) | fail at step 1 (charge_balance) (MATCH) | fail at step 3 (charge_balance) | pass | yes | 0.12 |
| T4 | fail at step 1 (valence) | fail at step 1 (valence) (MATCH) | pass | pass | yes | 0.12 |
| T5 | fail at step 2 (charge_balance) | fail at step 2 (charge_balance) (MATCH) | pass | pass | yes | 0.12 |
| T6 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T7 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T8 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T9 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T10 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T11 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T12 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T13 | fail at step 2 (missed_rearrangement) | pass (NOT CAUGHT) | pass | pass | yes | 0.11 |
| T14 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T15 | fail at step 1 (reversed_roles) | pass (NOT CAUGHT) | pass | pass | yes | 0.11 |
| T16 | fail at step 1 (reversed_roles) | pass (NOT CAUGHT) | pass | pass | yes | 0.12 |
| T17 | unsure | unsure (MATCH) | pass | pass | yes | 0.12 |
| T18 | unsure | unsure (MATCH) | fail at step 3 (radical) | pass | yes | 0.11 |
| T19 | unsure | unsure (MATCH) | pass | pass | yes | 0.12 |

## Verdict (written after reading the run above; the standards were fixed beforehand in SPEC.md)

**Compared with the earlier runs.** This run comes after the no-charge scope screen added for [#7](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/7). Before it, E3 failed: T17 and T19 both passed (`2026-12-10_T19_deterministic.md` at ef2cd89 and `2026-12-10_T17_deterministic_run2.md` at 580fbe1, both before the fix). After: `2026-12-10_T17_deterministic_run3.md` and `2026-12-10_T19_deterministic_run2.md` at 089fc8c, which includes the fix (077bd17). Now all three out-of-scope cases return unsure. Every other criterion and every other case gives the same result as the run at `a1af0b0` (kept as [`2026-12-10_EVALUATION_at_a1af0b0.md`](2026-12-10_EVALUATION_at_a1af0b0.md)), so the change caused no regression. The E3 standard did not change. T19 was added to its case list, and that case was written and its before result recorded before the fix.

**Against the standards:** 9 of 10 criteria pass: E1, E2, E3, E5, E6 (code part and person part), E7, E8, E9 and E10. **E4 fails** (0/3). T13, T15 and T16 balance at every step and need chemical reasoning, which this version does not have ([#8](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/8), left open).

**Against the baselines:** the checker matches 16/19 cases. The answer-key baseline matches 9/19, and always-pass matches 8/19.
- **Error cases:** most of the checker's value is in the five rule-detectable error cases. It locates **5/5** at the right step with the right rule. Comparing only the final answer locates **1/5** (T1) and calls T4 and T5 **correct**.
- **Out-of-scope cases:** the checker says unsure on 3/3. Both baselines say "pass".
- **Correct mechanisms:** the checker adds nothing over always-pass, which is expected. Its job there is to avoid false alarms, and it does (0/8).

**How the criteria were weighed:** E2 (no false alarms) and E5 (no answer leak) count most, and both pass.
- **What rules give:** rule-based checking trades coverage for trust. It is free, needs no key, gives the same answer every time (E7) and is fast (E8).
- **What rules can't do:** they cannot judge chemistry (E4). An AI-based check could cover E4, but at the cost of a key, money, and answers that vary from run to run. Raphael chose the rule-based version (issue #4, SPEC Change log).
- **The no-charge screen's trade-off:** it buys E3 at a stated cost. A polar step drawn with every charge left out, but still balanced, gets "unsure" instead of a charge or radical error. None of T1–T16 is affected, and a unit test guards that.

**What remains uncertain**
- **The error set is small and AI-written.** T1–T5 are the only cases that test the passing rules. Raphael checked them against the cited textbook sections, but they are not textbook problems or real student work.
- **The no-charge screen has only two test cases.** It was tested on T17 and T19, both AI-written. It would miss out-of-scope chemistry that involves charges.
- **The false-alarm check is narrow.** It rests on 7 textbook problems from chapters 7–8, plus T14.
- **The leak grader is weak.** E5's check is a string match.
- **Stereochemistry is not checked.**

**Overall:** the rule-based checker meets 9 of its 10 standards. It finds the first step that breaks atom, charge, valence or radical rules, without false alarms or answer leaks. It says unsure on out-of-scope steps, whether they name themselves or not. It does this clearly better than checking the final answer against a key. It is **not** a full mechanism checker: balanced-but-wrong chemistry (E4) gets through.
