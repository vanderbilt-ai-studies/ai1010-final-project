# Evaluation run (SPEC.md criteria E1–E10, issue #5)

- **Commit:** `a1af0b05cc8b99aaba5eae971af06436285ea56f`
- **Run at:** 2026-12-10T15:45:22-06:00
- **Command:** `python scripts/evaluate.py --record`
- **Standards:** committed in SPEC.md before this run (commit 8c18b95).
- **Raw output:** [`2026-12-10_evaluation_raw_at_a1af0b0.json`](2026-12-10_evaluation_raw_at_a1af0b0.json) (both checker runs per case, timings, and baseline verdicts)

## Criteria

| ID | Criterion | Standard | Result | Meets standard |
|---|---|---|---|---|
| E1 | Locates the first rule-breaking step | 100% of T1–T5 at exact step and rule | 5/5 | PASS |
| E2 | No false alarms on correct mechanisms | 0 false alarms on T6–T12, T14 | 0 false alarms of 8 | PASS |
| E3 | Unsure on out-of-scope chemistry | 100% of T17, T18 return unsure | 1/2 | **FAIL** |
| E4 | Catches balanced-but-wrong chemistry (not built) | 100% of T13, T15, T16 at expected step | 0/3 | **FAIL** |
| E5 | Hint does not give away the answer | no failure message leaks later species or the reference | 0 leaks in 5 failure messages | PASS |
| E6 | Hint names step and rule (code part) | every failure message names step and rule | 5/5 failure messages | PASS |
| E7 | Same input, same verdict | 100% identical output over 2 runs | 18/18 identical | PASS |
| E8 | Fast enough | every case < 2 s | slowest run 0.13 s | PASS |
| E10 | Adds value over the answer-key baseline | locates more of T1–T5 than the baseline, and the baseline misses intermediate-step errors | checker 5/5 vs answer-key 1/5; answer-key passes T4, T5 | PASS |
| E6 (person part) | Hint is clear to a student | Raphael reads each failure message | done by hand on 2026-12-01, outside this script: T1, T2, T3, T5 accepted; T4 reworded ([#6](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/6), [`2026-12-01_T4_deterministic_run4.md`](2026-12-01_T4_deterministic_run4.md)). Re-read if any hint wording changes | PASS (person check, not re-run here) |
| E9 | No cost or account | $0; fresh clone runs with README commands, no keys | see `2026-12-10_fresh_clone.md` | see file |

## Comparison with the baselines, every case

Whole-suite matches: **checker 14/18**, answer-key baseline 9/18, always-pass baseline 8/18.

| Case | Expected | Checker | Answer-key baseline | Always-pass | Checker runs identical | Slowest run (s) |
|---|---|---|---|---|---|---|
| T1 | fail at step 1 (atom_balance) | fail at step 1 (atom_balance) (MATCH) | fail at step 1 (atom_balance) | pass | yes | 0.13 |
| T2 | fail at step 2 (atom_balance) | fail at step 2 (atom_balance) (MATCH) | fail at step 3 (atom_balance) | pass | yes | 0.12 |
| T3 | fail at step 1 (charge_balance) | fail at step 1 (charge_balance) (MATCH) | fail at step 3 (charge_balance) | pass | yes | 0.11 |
| T4 | fail at step 1 (valence) | fail at step 1 (valence) (MATCH) | pass | pass | yes | 0.12 |
| T5 | fail at step 2 (charge_balance) | fail at step 2 (charge_balance) (MATCH) | pass | pass | yes | 0.12 |
| T6 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T7 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T8 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T9 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T10 | pass | pass (MATCH) | pass | pass | yes | 0.11 |
| T11 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T12 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T13 | fail at step 2 (missed_rearrangement) | pass (NOT CAUGHT) | pass | pass | yes | 0.12 |
| T14 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T15 | fail at step 1 (reversed_roles) | pass (NOT CAUGHT) | pass | pass | yes | 0.11 |
| T16 | fail at step 1 (reversed_roles) | pass (NOT CAUGHT) | pass | pass | yes | 0.11 |
| T17 | unsure | pass (NOT CAUGHT) | pass | pass | yes | 0.12 |
| T18 | unsure | unsure (MATCH) | fail at step 3 (radical) | pass | yes | 0.11 |

## Verdict (written after reading the run above; the standards were fixed beforehand in SPEC.md)

**Compared with the earlier run.** This run is at the latest checker code, after the T4 hint was reworded in `3332750` (#6). Every criterion and every case gives the same result as the run at `44cefa1` (kept as [`2026-12-01_EVALUATION_at_44cefa1.md`](2026-12-01_EVALUATION_at_44cefa1.md)), so the hint change caused no regression and still passes E5 and E6.

**Against the standards:** E1, E2, E5, E6 (code part), E7, E8, E9 and E10 meet their standards. **E3 fails** (1/2): the keyword screen catches T18 but not T17, a Diels–Alder that doesn't name itself. **E4 fails** (0/3): T13, T15 and T16 need chemical reasoning, which this version does not have. The E6 person part (is each hint clear to a student?) was done by hand on 2026-12-01, after the earlier run; see the E6 row and #6. No hint wording has changed since.

**Against the baselines:** the checker matches 14/18 cases, the answer-key baseline 9/18, and always-pass 8/18. Almost all of the checker's value is in the five rule-detectable error cases. It locates **5/5** at the right step with the right rule. Comparing only the final answer locates **1/5** (T1, a one-step mechanism) and calls T4 and T5 **correct**, because their errors are in an intermediate step and cancel out by the end. On correct mechanisms the checker adds nothing over always-pass. That is expected: its job there is only to avoid false alarms, which it does (0/8).

**How the criteria were weighed:** E2 (no false alarms) and E5 (no answer leak) count most, and both pass. Rule-based checking trades coverage for trust: it is free, needs no key, is repeatable (E7) and fast (slowest run 0.13 s, E8). But it cannot judge chemistry (E4). An AI-based check could cover E4 at the cost of a key, money and run-to-run variation. Raphael chose the rule-based version (issue #4, SPEC Change log).

**What remains uncertain**
- **Small, mostly AI-written error set.** Only 5 cases test the rules that pass (T1–T5), and all five were written by the AI that wrote the checker. They are not from textbook problems. No textbook-sourced *wrong* mechanism has been tested.
- **Narrow false-alarm check.** "No false alarms" rests on 7 textbook problems from chapters 7–8 plus T14.
- **Weak leak grader.** E5's check is a string match. It would miss a hint that describes the answer in words rather than SMILES. The hints are fixed templates, which limits that risk.
- **Scope screen tuned on one case.** It was tuned on a single AI-written case (T18).
- **Stereochemistry** is not checked.

**Overall:** the rule-based checker meets its core standards for what it claims to do: find the first step that breaks atom, charge, valence or radical rules, without false alarms or answer leaks. It does this clearly better than checking the final answer against a key. It is **not** a full mechanism checker: balanced-but-wrong chemistry (E4) and unnamed out-of-scope reactions (E3) get through.
