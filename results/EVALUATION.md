# Evaluation run (SPEC.md criteria E1–E10, issue #5)

- **Commit:** `44cefa155a01435bd9e4416d0a24162cd775f25d`
- **Run at:** 2026-12-01T17:04:21-06:00
- **Command:** `python scripts/evaluate.py --record`
- **Standards:** committed in SPEC.md before this run (commit 8c18b95).
- **Raw output:** [`2026-12-01_evaluation_raw.json`](2026-12-01_evaluation_raw.json) (both checker runs per case, timings, and baseline verdicts)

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
| E8 | Fast enough | every case < 2 s | slowest run 0.12 s | PASS |
| E10 | Adds value over the answer-key baseline | locates more of T1–T5 than the baseline, and the baseline misses intermediate-step errors | checker 5/5 vs answer-key 1/5; answer-key passes T4, T5 | PASS |
| E6 (person part) | Hint is clear to a student | Raphael reads each failure message | not yet done | pending |
| E9 | No cost or account | $0; fresh clone runs with README commands, no keys | see `2026-12-01_fresh_clone.md` | see file |

## Comparison with the baselines, every case

Whole-suite matches: **checker 14/18**, answer-key baseline 9/18, always-pass baseline 8/18.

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
| T10 | pass | pass (MATCH) | pass | pass | yes | 0.11 |
| T11 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T12 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T13 | fail at step 2 (missed_rearrangement) | pass (NOT CAUGHT) | pass | pass | yes | 0.12 |
| T14 | pass | pass (MATCH) | pass | pass | yes | 0.12 |
| T15 | fail at step 1 (reversed_roles) | pass (NOT CAUGHT) | pass | pass | yes | 0.12 |
| T16 | fail at step 1 (reversed_roles) | pass (NOT CAUGHT) | pass | pass | yes | 0.12 |
| T17 | unsure | pass (NOT CAUGHT) | pass | pass | yes | 0.11 |
| T18 | unsure | unsure (MATCH) | fail at step 3 (radical) | pass | yes | 0.11 |
