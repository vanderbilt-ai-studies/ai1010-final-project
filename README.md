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

## How it works

1. Student enters a starting material, reagents/conditions, and each mechanism step.
2. A scope check (code) answers "unsure" if the conditions or arrows describe a radical or pericyclic mechanism.
3. Deterministic checks run next: atom balance, charge balance, valence limits, unexpected radicals.
4. A reasoned check evaluates whether each arrow is chemically sensible for the conditions.
5. The tool stops at the **first** failing step and explains it.

See `SPEC.md` for the full specification and acceptance criteria.

## How to run

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -m orgo_checker tests/cases/T1.yaml                 # deterministic checks only, prints JSON
.venv/bin/python -m orgo_checker --checks full tests/cases/T1.yaml   # deterministic + reasoned (AI) check
.venv/bin/python -m pytest                                           # unit tests (no API calls)
```

The reasoned check calls the Anthropic API (`claude-opus-5-5`) and reads the key only from the `ANTHROPIC_API_KEY` environment variable. Without it, any step that needs the reasoned check comes back `blocked`, not passed. Don't put the key in the repo. `.env` files are ignored by git.

## Evidence in this repo

- `SPEC.md`: working specification; each revision links the issue or result that caused it
- `CLAUDE.md`: instructions given to the coding agent
- `tests/`: 18 mechanism cases with expected outcomes (T1 to T5 deterministic errors, T6 to T12 correct textbook mechanisms, T13 to T18 reasoned-check and out-of-scope cases)
- `results/`: raw outputs; each file names its inputs and the commit it ran against
- GitHub issues: decisions, failures, and blocked work

## AI use and disclosure

This project is built with Claude Code. The AI drafts and runs code; I make the decisions, check results against chemistry I can verify myself, and record what worked and what didn't. Test problems are adapted from my Organic Chemistry textbook and problem sets, with the chapter or problem set cited for each case in `tests/`. Reference answers come from those sources, not from the AI.

Textbook: *Organic Chemistry*, 5e (read on Kortext). Cases T6 to T12 are taken from specific problems and solutions in it (cited in each case file) and marked `source.status: confirmed`. Exception: T1 to T5 were drafted by Claude Code as standard SN1/SN2/E1 problems with deliberate errors. They cite a textbook section (7.3 or 7.9) and stay `unconfirmed` until I check the exact pages. T13 to T18 (AC6 to AC8) were also written by Claude Code as deliberate test cases. They are not from the textbook and are marked `unconfirmed`.

The reasoned check itself uses an AI model (Claude, through the Anthropic API) to judge each step. Its verdicts are only as good as the recorded runs in `results/` show.

## Status

Early build.

- **Deterministic checks** (atoms, charge, valence, radicals): built. They matched the expected verdict on T1 to T12 (`results/2026-12-01_T*_deterministic.md`). They caught the planted error at the right step in T1 to T5 (AC1 to AC4) and raised no false alarm on the seven correct textbook mechanisms T6 to T12 (AC5). As expected, they do not catch T13, T15, T16, or T17, which need the reasoned check. A code scope check now runs first and answers "unsure" for radical or pericyclic wording. After it was added, T18 (an out-of-scope radical mechanism) gives "unsure" as expected, and T1 to T12 and T14 still match (`results/2026-12-01_T*_deterministic_run2.md`, issue #3). The scope check is a keyword screen tuned on a case Claude wrote, so it has not been tested on independent input.
- **Reasoned (AI) check:** code is built and unit-tested without API calls, but it has **not been run against the API yet**. No `ANTHROPIC_API_KEY` was set, so every full run that reached it is recorded as BLOCKED (`results/2026-12-01_T*_full.md`, issue #4). AC6 to AC8 are therefore untested.
- T1 to T5 and T13 to T18 sources are unconfirmed. Stereochemistry is not checked.

Nothing beyond that should be read as working until a result file shows it.
