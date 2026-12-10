# Meeting prep: TA consult (Ryan Li)

One page for the consult. Numbers come from `results/EVALUATION.md` (first run at 44cefa1; rerun and recorded at a1af0b0 with the same results).

## 30-second pitch

Students make errors in the middle of a mechanism, but they only check their final product against the answer key. The Orgo Mechanism Checker reads a mechanism step by step and reports the **first** step that breaks a rule. It gives a hint, not the answer. It is rule-based (RDKit, no AI at run time, no API key, $0) and says "unsure" for chemistry it doesn't cover.

## 2-minute demo

```bash
.venv/bin/python -m orgo_checker tests/cases/T4.yaml   # SN2 with a 5-bond carbon: valence error at step 1
.venv/bin/python scripts/run_all.py                    # all 22 cases: 19 MATCH, 3 NOT CAUGHT
.venv/bin/python scripts/evaluate.py                   # E1–E10 vs baselines
```

What to point out in T4: atoms and charge both balance, so only the valence check catches it. The answer-key baseline (start vs final product only) **passes** T4 and T5. That is the clearest case for checking each step.

## Numbers

| | Result |
|---|---|
| Criteria met | 9 of 10 (E4 fails; E3 fixed in #7) |
| Error cases located at the exact step and rule (T1–T5, T20–T22) | checker 8/8, answer-key baseline 2/8 |
| False alarms on correct textbook mechanisms (T6–T12, T14) | 0 of 8 |
| Whole suite (22 cases) | checker 19, answer-key 10, always-pass 8 |
| Same output on repeat runs / slowest run | 22/22 / 0.16 s |

## Five decisions and why

1. **Rule-based, no API key** (#4): it's free, gives the same output every time, and anyone can run it from a fresh clone. Cost: it can't judge whether an arrow makes chemical sense.
2. **Scope check first** (#3): radical and pericyclic chemistry gets "unsure" instead of a wrong "error" (T18).
3. **Compare each step with the previous step** (#2): one early mistake doesn't make every later step fail, and the error lands at the right step (T2).
4. **Corrected the T13 substrate** (440e1b3): the first version didn't test what it claimed to. I fixed the case, not the checker.
5. **Standards before results** (#5, 8c18b95): the pass bars were committed before the evaluation ran, so I couldn't move them afterward.

## Weak spots (say them before he asks)

- **E4 (0/3):** mechanisms that balance but are chemically wrong aren't caught: a missed hydride shift (T13) and swapped roles (T15, T16).
- **E3 was fixed late (#7):** the no-charge screen catches T17 and T19, but it is tested only on AI-written cases and misses out-of-scope chemistry with charges.
- **Case sources:** T6–T12 are confirmed from Klein & Starkey 5e. T1–T5 were written by AI and checked by me against §7.3/§7.9; T13–T19 were written by AI and are **not confirmed**. All SMILES were checked against PubChem names.
- The repo is public right now (after the move to the org); I asked Ryan to make it private.

## Questions to ask Ryan

1. Is the evaluation (E1–E10 plus two baselines) enough, or should I add cases from real student work?
2. Does writing E4 down as "not built" count as an honest limitation, or should I build part of it?
3. Can you make the repo private (or give me admin)?
4. Anything on the board entry or README that's missing for the rubric?

## What I'd do next

- Add a reasoned check for chemistry that balances but is wrong (carbocation stability, nucleophile/electrophile roles).
- Detect pericyclic patterns from structure, not keywords.
- Test on wrong mechanisms from real homework.
