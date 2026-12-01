# Orgo Mechanism Checker

A tool that checks an organic chemistry reaction mechanism one arrow-pushing step at a time and tells you where the **first** wrong step is, and why, instead of just handing you the answer.

> AI 1010-01 final project, "Swing for the fences." Author: Raphael Reins (solo project; all contributions and decisions are mine, with AI assistance as described below).

## Start here (most important decisions and where their records are)

| Decision | Why | Record |
|---|---|---|
| Report only the **first** wrong step and explain it | Students learn from the error, not the answer key | SPEC.md, "Behavior" |
| Split checking into **deterministic checks** (atoms, charge, valence) and **reasoned checks** (is this arrow pushing plausible?) | Chemistry correctness is the stretch; an LLM alone will sometimes sound right and be wrong | SPEC.md, AC1 to AC4 |
| Never claim a mechanism is correct without evidence | A "correct" verdict must come from passing checks, not from confident wording | `results/` |
| Failed and blocked cases are recorded, not hidden | Honest evidence is worth more than a clean-looking score | `results/`, GitHub issues |

## Ambition

**What it will make possible.** A student working a mechanism problem set at 11 PM has no one to ask. Answer keys show the final mechanism but not *why a specific step was wrong*. This tool will let a student type or paste their mechanism, step by step, and get back feedback on the first step that breaks the rules, such as a nucleophile attacking the wrong atom, an arrow that doesn't conserve charge, or a carbocation rearrangement that was skipped.

**Who it is for.** A student in a first-year organic chemistry course (e.g., an Organic Chemistry I student working problem sets and preparing for exams).

**Why it matters.** Mechanisms are where students lose the most points, and the usual feedback ("wrong, see the key") doesn't show where thinking went off track.

**What makes it a stretch.** Chemistry correctness is hard. Language models can write fluent but wrong mechanism explanations. The stretch goal is a checker that is *reliable enough to trust*, measured against textbook-style problems, with every failure documented. Some cases (for example, subtle stereochemistry or competing pathways) may not work, and that is recorded rather than hidden.

## Opportunity

**What AI enables.** An AI agent can read a student's free-form mechanism, compare it against the reaction conditions, and explain *in words* what went wrong at a specific step. That kind of per-student feedback used to require a tutor.

**What expertise I bring.** I am currently taking Organic Chemistry and Organic Chemistry Lab (Fall 2026), so I know the mistakes students actually make and can judge whether the tool's feedback is right.

## How it works (planned)

1. Student enters a starting material, reagents/conditions, and each mechanism step.
2. Deterministic checks run first: atom balance, charge balance, valence limits.
3. A reasoned check evaluates whether each arrow is chemically sensible for the conditions.
4. The tool stops at the **first** failing step and explains it.

See `SPEC.md` for the full specification and acceptance criteria.

## How to run

Only the deterministic checks (atoms, charge, valence, radicals) exist so far.

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -m orgo_checker tests/cases/T1.yaml   # check one case, prints JSON
.venv/bin/python -m pytest                             # unit tests + case-file checks
```

## Evidence in this repo

- `SPEC.md`: working specification; each revision links the issue or result that caused it
- `CLAUDE.md`: instructions given to the coding agent
- `tests/`: 12 mechanism cases with expected outcomes (T1 to T5 wrong mechanisms, T6 to T12 correct mechanisms from the textbook)
- `results/`: raw outputs; each file names its inputs and the commit it ran against
- GitHub issues: decisions, failures, and blocked work

## AI use and disclosure

This project is built with Claude Code. The AI drafts and runs code; I make the decisions, check results against chemistry I can verify myself, and record what worked and what didn't. Test problems are adapted from my Organic Chemistry textbook and problem sets, with the chapter or problem set cited for each case in `tests/`. Reference answers come from those sources, not from the AI.

Textbook: *Organic Chemistry*, 5e (read on Kortext). Cases T6 to T12 are taken from specific problems and solutions in it (cited in each case file) and marked `source.status: confirmed`. Exception: T1 to T5 were drafted by Claude Code as standard SN1/SN2/E1 problems with deliberate errors. They cite a textbook section (7.3 or 7.9) and stay `unconfirmed` until I check the exact pages.

## Status

Early build. The deterministic checker (atoms, charge, valence, radicals) is built and matched the expected verdict on all 12 cases (`results/2026-12-01_T*_deterministic.md`): it caught the planted error at the right step in T1 to T5 (AC1 to AC4) and raised no false alarm on the seven correct textbook mechanisms T6 to T12 (AC5). T1 to T5 sources are not yet confirmed. Stereochemistry is not checked, the reasoned (arrow-pushing) check is not built, and AC6 to AC8 have no test cases yet. Nothing beyond that should be read as working until a result file shows it.
