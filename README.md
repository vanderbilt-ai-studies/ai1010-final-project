# Orgo Mechanism Checker

A rule-based tool that checks an organic chemistry mechanism one step at a time and tells you where the **first** step is that breaks a rule (atoms, charge, valence, unexpected radicals), instead of just handing you the answer.

> AI 1010-01 final project, "Swing for the fences." Author: Raphael Reins (solo project; all contributions and decisions are mine, with AI assistance as described below).

## Start here: key decisions and where their records are

| Decision | Why | Record |
|---|---|---|
| Report only the **first** wrong step and explain it | Students learn from the error, not the answer key | SPEC.md, Intended behavior 4; AC4 |
| This version is **rule-based only** (RDKit + a keyword scope screen), no AI at run time | I chose not to use an API key. Rules give checkable, repeatable verdicts, and no setup is needed | SPEC.md Change log; issue #4 (closed) |
| Compare each step to the **previous** step; fixed check order (atoms, charge, valence, radicals); report only the first failing rule | Makes "first wrong step" well defined | SPEC.md; issue #2 |
| Run a **scope screen first**: radical/pericyclic wording gives "unsure" | Otherwise the radical rule calls a correct radical mechanism wrong | SPEC.md; issue #3 |
| Never claim a mechanism is correct beyond what the checks cover | A pass means "balanced, valid valences, no unexpected radicals", not "chemically right" | SPEC.md, Intended behavior 5 |
| Failed, untestable, and blocked cases are kept and recorded, not hidden | Honest evidence is worth more than a clean-looking score | `results/`, GitHub issues |

## What works and what does not

From [`results/SUMMARY.md`](results/SUMMARY.md): all 18 cases ran against one commit (`dbfd6c1`). Result: **14 MATCH, 4 NOT CAUGHT, 0 MISMATCH, 0 BLOCKED.**

**Works (a result file shows it):**
- **AC1 to AC4:** catches an atom-count error (T1, T2), a charge error (T3), and an impossible valence (T4) at the right step, and stops at the first wrong step when a later step is also wrong (T5).
- **AC5:** raises no false alarm on seven correct mechanisms from the textbook (T6 to T12: SN2, SN1, E1, E2, electrophilic addition, a correct hydride shift), nor on T14.
- **AC8, partly:** answers "unsure" for a radical chain mechanism described with radical wording (T18).

**Does not work (recorded as NOT CAUGHT):**
- **AC6, missed rearrangement (T13):** not built. A skipped hydride shift is balanced, so the rules pass it.
- **AC7, reversed nucleophile/electrophile or acid/base roles (T15, T16):** not built, for the same reason.
- **AC8 for a mechanism that doesn't name itself (T17, a Diels–Alder):** the keyword screen misses it, and the rules pass it.

These four cases are kept, with their expected results unchanged, as documented gaps for a future reasoning check.

## Limitations

- **A pass is not proof the chemistry is right.** The checker only tests atoms, charge, valence, and unpaired electrons. A balanced but chemically wrong step passes (see T13, T15, T16).
- **The scope screen is a keyword list** (light/hν, peroxide, AIBN, homolysis, radical, cycloaddition, Diels–Alder, …). It was tuned on one case, T18, which the AI wrote, so it is untested on independent input. A radical or pericyclic mechanism described without those words is not caught.
- **Many test cases are AI-written and unconfirmed.** T1 to T5 (error cases) were drafted by Claude Code and cite only a textbook section. T13 to T18 were written by Claude Code and are not from the textbook. Only T6 to T12 come from specific textbook problems and are confirmed.
- **Stereochemistry is not checked**, nor are kinetics or yields.
- **AC6 and AC7 are not built.** They need reasoning about chemistry that rules over SMILES cannot do.
- **Input is typed SMILES and text.** There is no drawing input.

## How to run

From a fresh clone (macOS/Linux, Python 3.9 or newer). No API key or environment variables are needed.

```bash
git clone https://github.com/raphaelreins07-hash/ai1010-final-project.git
cd ai1010-final-project
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/run_all.py
```

`run_all.py` runs all 18 cases and prints expected vs actual for each; it writes nothing. Other commands:

```bash
.venv/bin/python -m pytest                             # unit tests
.venv/bin/python -m orgo_checker tests/cases/T5.yaml   # check one case, full JSON report
.venv/bin/python scripts/run_all.py --record           # write result files + results/SUMMARY.md (needs a clean git tree)
```

## How it works

1. The student enters starting materials, conditions, and each step (the species present after the step as SMILES, plus a short description of the arrows).
2. **Scope screen (code):** if the conditions or arrows describe a radical or pericyclic mechanism, the answer is "unsure" and no step is checked.
3. **Rule checks (RDKit), step by step against the previous step:** atom balance, charge balance, valence, unexpected radicals.
4. The tool stops at the **first** failing rule of the first failing step and gives a hint, not the full mechanism. If every step passes, it says which checks ran and that nothing else was checked.

See [`SPEC.md`](SPEC.md) for the full specification, acceptance criteria, and Change log.

## Ambition

**What it will make possible.** A student working a mechanism problem set at 11 PM has no one to ask. Answer keys show the final mechanism but not *why a specific step was wrong*. This tool lets a student type their mechanism step by step and get feedback on the first step that breaks a rule. A later version with a reasoning check could also catch a nucleophile attacking the wrong atom or a skipped carbocation rearrangement (SPEC.md, Stretch goals).

**Who it is for.** A student in a first-year organic chemistry course (e.g., an Organic Chemistry I student working problem sets and preparing for exams).

**Why it matters.** Mechanisms are where students lose the most points, and the usual feedback ("wrong, see the key") doesn't show where thinking went off track.

**What makes it a stretch.** Chemistry correctness is hard. The goal is a checker that is *reliable enough to trust*, measured against textbook problems, with every failure documented. This version gets there only for the rule-based part. The reasoning part is recorded as not built rather than faked.

## Opportunity

**What AI enables.** An AI coding agent built and tested this tool with me. A future version could use an AI model to explain in words what went wrong at a step. A version of that check was built (commit `5a3fa95`) but never run, and was removed when I decided not to use an API key.

**What expertise I bring.** I am currently taking Organic Chemistry and Organic Chemistry Lab (Fall 2026), so I know the mistakes students actually make and can judge whether the tool's feedback is right.

## Evidence in this repo

- `SPEC.md`: working specification; each revision has a dated Change log row linking the issue or result that caused it
- `CLAUDE.md`: instructions given to the coding agent
- `tests/cases/`: 18 mechanism cases with expected outcomes and sources (format in `tests/README.md`)
- `results/SUMMARY.md`: one table of all 18 cases from a single run, linking each result file
- `results/`: every earlier run is kept too, including the BLOCKED runs of the removed AI check (`*_full*.md`)
- GitHub issues: decisions (#1, #2), a fixed failure (#3), and the dropped AI check (#4)

## Data notice

The checker runs entirely on your computer. It reads the case file you give it, prints its report, and (only with `run_all.py --record`) writes result files into `results/` in this folder. It sends nothing to any outside service and makes no network calls. Installing dependencies with `pip` downloads packages from PyPI, which is subject to PyPI's own policies.

## AI use and disclosure

This project was built with Claude Code (Anthropic's coding agent, running the Claude Opus 5.5 model). The AI wrote and ran the code, drafted the specification changes and test cases I asked for, and recorded results. I made the decisions: the scope, the check order, scope check first, and dropping the API-based check. I chose the textbook problems for T6 to T12 and checked the chemistry I could verify myself.

- **Textbook:** *Organic Chemistry*, 5e (read on Kortext). T6 to T12 come from specific problems and solutions in it, are cited in each case file, and are marked `source.status: confirmed`.
- **AI-written cases:** T1 to T5 were drafted by Claude Code as standard SN1/SN2/E1 problems with deliberate errors. They cite a textbook section (7.3 or 7.9) and stay `unconfirmed` until I check the exact pages. T13 to T18 were written by Claude Code as deliberate test cases, are not from the textbook, and are `unconfirmed`.
- **At run time** the checker uses no AI. Every verdict comes from code (RDKit and the keyword screen).
- **Validation record:** `tests/` (unit tests and case files) and `results/` (`SUMMARY.md` plus every raw run). Changes made after reviewing results: T13 was moved off the T12 substrate because skipping that shift is not an error; T18's radical-rule conflict led to the scope screen (issue #3); the API-based check was dropped (issue #4).
- **Credits:** RDKit (cheminformatics: SMILES parsing, valence and charge), PyYAML, pytest.
