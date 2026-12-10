# Orgo Mechanism Checker

A rule-based tool that checks an organic chemistry mechanism one step at a time and tells you where the **first** step is that breaks a rule (atoms, charge, valence, unexpected radicals), instead of just handing you the answer.

Project Lead: Raphael Reins, raphael.e.reins@vanderbilt.edu

> AI 1010-01 final project, "Swing for the fences." Solo project: all contributions and decisions are mine, with AI assistance as described below.

## Start here: key decisions and where their records are

The five most consequential decisions, each linked to where it shows. [`docs/decision_record.md`](docs/decision_record.md) quotes my own instructions to the agent from the session transcript, with times, next to the commits they led to. The full text of every instruction is in [`docs/agent_instructions.md`](docs/agent_instructions.md).

| Decision | Why | Record |
|---|---|---|
| **Rule-based only:** dropped the AI (API-based) reasoned check rather than keep an optional mode | I chose not to use an API key. Rules give checkable, repeatable, free verdicts. The cost is that AC6/AC7 are not built | [#4](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/4) (closed, dropped by choice), SPEC [04d489b](https://github.com/vanderbilt-ai-studies/ai1010-final-project/commit/04d489b), code [e0d8b4e](https://github.com/vanderbilt-ai-studies/ai1010-final-project/commit/e0d8b4e); my instruction, quoted from the transcript: [decision record](docs/decision_record.md#5-no-api-key-rule-based-only-keep-the-failing-cases) |
| **Scope screen first:** radical/pericyclic wording gives "unsure" before any rule runs | The radical rule called a correct radical mechanism (T18) wrong. I chose "scope check first" over the other options in the issue | [#3](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/3) (before/after results in the closing comment), SPEC [cd033ac](https://github.com/vanderbilt-ai-studies/ai1010-final-project/commit/cd033ac), code [c260c3e](https://github.com/vanderbilt-ai-studies/ai1010-final-project/commit/c260c3e); my instruction, quoted from the transcript: [decision record](docs/decision_record.md#4-scope-check-first) |
| **Compare each step to the previous step**, with a fixed check order, reporting only the first failing rule | Makes "first wrong step" well defined. Without it, T5 would not test AC4 | [#2](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/2), SPEC [36497c3](https://github.com/vanderbilt-ai-studies/ai1010-final-project/commit/36497c3); my instruction, quoted from the transcript: [decision record](docs/decision_record.md#2-step-comparison-check-order-radicals) |
| **Corrected a requested test case:** T13 (missed hydride shift) was moved off the T12 substrate (the agent flagged the problem; the change was kept) | On 2-bromo-2,3-dimethylpentane the shift goes tertiary to tertiary, so skipping it is not an error. 2-bromo-3-methylbutane (secondary to tertiary) tests AC6 properly | [440e1b3](https://github.com/vanderbilt-ai-studies/ai1010-final-project/commit/440e1b3), SPEC Change log, T13 `notes`; my instruction, quoted from the transcript: [decision record](docs/decision_record.md#3-error-cases-first-and-no-invented-sources) |
| **Standards before results:** evaluation criteria, standards and baselines were committed before the run that judges them | So the score can't be tuned after the fact | [#5](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/5), SPEC [8c18b95](https://github.com/vanderbilt-ai-studies/ai1010-final-project/commit/8c18b95), then [`results/EVALUATION.md`](results/EVALUATION.md); my instruction, quoted from the transcript: [decision record](docs/decision_record.md#6-hand-the-remaining-work-to-the-agent) |

Also: a pass never means "correct", only "balanced, valid valences, no unexpected radicals" (SPEC, Intended behavior 5). Failed, untestable and blocked runs are all kept in `results/`.

## What works and what does not

**Latest tested version.** The checker code (`orgo_checker/`) last changed at `f8e3839`, which reworded the valence hint after my hint review ([#9](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/9)); before that, `077bd17` added the no-charge scope screen ([#7](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/7)). All 22 cases were recorded at `7ea36c2` ([`results/SUMMARY.md`](results/SUMMARY.md): **19 MATCH, 3 NOT CAUGHT, 0 MISMATCH, 0 BLOCKED**), including T20–T22, three wrong mechanisms I supplied; only the T4 and T21 hint text changed from the run at `82ca004` ([`results/2026-12-10_SUMMARY_at_82ca004.md`](results/2026-12-10_SUMMARY_at_82ca004.md)). Earlier summaries are kept: before the #7 fix ([`results/2026-12-10_SUMMARY_at_3dc391d.md`](results/2026-12-10_SUMMARY_at_3dc391d.md)), where T17 was NOT CAUGHT, and after it ([`results/2026-12-10_SUMMARY_at_089fc8c.md`](results/2026-12-10_SUMMARY_at_089fc8c.md), 16/19); T1–T19 give the same results in all later runs, so there was no regression. The evaluation was rerun at `5f984c6` ([`results/EVALUATION.md`](results/EVALUATION.md)); the earlier runs are kept as [`results/2026-12-10_EVALUATION_at_13dc2a2.md`](results/2026-12-10_EVALUATION_at_13dc2a2.md), [`results/2026-12-10_EVALUATION_at_124d4dd.md`](results/2026-12-10_EVALUATION_at_124d4dd.md), [`results/2026-12-10_EVALUATION_at_a1af0b0.md`](results/2026-12-10_EVALUATION_at_a1af0b0.md) and [`results/2026-12-01_EVALUATION_at_44cefa1.md`](results/2026-12-01_EVALUATION_at_44cefa1.md). A fresh clone of `4e3cf2e` from the organization URL ran with only `HOME` and `PATH` set and gave the same 19 MATCH ([`results/2026-12-10_fresh_clone_run4.md`](results/2026-12-10_fresh_clone_run4.md); earlier clones: [`results/2026-12-10_fresh_clone_run3.md`](results/2026-12-10_fresh_clone_run3.md), [`results/2026-12-10_fresh_clone_run2.md`](results/2026-12-10_fresh_clone_run2.md), [`results/2026-12-10_fresh_clone.md`](results/2026-12-10_fresh_clone.md), [`results/2026-12-01_fresh_clone.md`](results/2026-12-01_fresh_clone.md)). Tag [`v1.0`](https://github.com/vanderbilt-ai-studies/ai1010-final-project/releases/tag/v1.0) marks the submitted version.

**Verdict ([`results/EVALUATION.md`](results/EVALUATION.md), standards in SPEC committed first):**
- **Meets 9 of 10 criteria:** E1, E2, E3, E5, E6, E7, E8, E9, E10. For E6, I read every hint: on Dec 1 I had the T4 hint reworded (#6); on Dec 10 I kept the T20 and T22 hints and had the SMILES taken out of the valence hint ([#9](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/9), [review](docs/hint_review_T20-T22.md)). I re-read the new T4/T21 wording and accepted it. E3 failed (1/2) until the no-charge screen ([#7](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/7)); it now passes 3/3, including T19, which was written before the fix.
- **Fails 1:** E4 (0/3 balanced-but-wrong cases; not built, [#8](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/8)).
- **Against the baseline:** the checker locates **8/8** rule-breaking errors (T1–T5 and my T20–T22). Checking only the final answer against a key locates **2/8** and calls T4, T5, T20 and T21 correct.
- **Whole-suite score:** 19/22, vs 10/22 for the answer-key baseline and 8/22 for "always pass". Much of the 19 comes from correct mechanisms that only need no false alarm, so the score overstates what the checker judges.

**Works (a result file shows it):**
- **AC1 to AC4:** catches an atom-count error (T1, T2), a charge error (T3), and an impossible valence (T4) at the right step, and stops at the first wrong step when a later step is also wrong (T5).
- **AC5:** raises no false alarm on seven correct mechanisms from the textbook (T6 to T12: SN2, SN1, E1, E2, electrophilic addition, a correct hydride shift), nor on T14.
- **AC8:** answers "unsure" for a radical chain mechanism described with radical wording (T18, keyword screen), and for a Diels–Alder (T17) and a [3,3] rearrangement (T19) that don't name themselves (no-charge screen, #7).

**Does not work (recorded as NOT CAUGHT):**
- **AC6, missed rearrangement (T13):** not built. A skipped hydride shift is balanced, so the rules pass it.
- **AC7, reversed nucleophile/electrophile or acid/base roles (T15, T16):** not built, for the same reason.

These three cases are kept, with their expected results unchanged, as documented gaps for a future reasoning check.

## Limitations

- **A pass is not proof the chemistry is right.** The checker only tests atoms, charge, valence, and unpaired electrons. A balanced but chemically wrong step passes (see T13, T15, T16).
- **The scope screens are simple.** The keyword list (light/hν, peroxide, AIBN, homolysis, radical, cycloaddition, Diels–Alder, …) was tuned on T18. The no-charge screen ([#7](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/7)) flags a step whose molecules change with no charged atom, so it misses out-of-scope chemistry that involves charges. It also gives "unsure" instead of an error if a student leaves out every charge in a polar step that still balances. Both screens are tested only on AI-written cases (T17, T18, T19).
- **The evidence for error detection is thin:** 8 rule-detectable error cases. The AI wrote T1–T5; I supplied T20–T22, but they test the same three rules again and are not graded student work. No wrong mechanism from the textbook has been tested.
- **Many test cases are AI-written.** T1 to T5 (error cases) were drafted by Claude Code, not taken from textbook problems; I checked them against the cited textbook sections on 2026-12-10 and they are now confirmed ([checklist](docs/textbook_check_T1-T5.md)). T13 to T19 were written by Claude Code, are not from the textbook, and are still unconfirmed. T20 to T22 are wrong mechanisms I gave the agent (Claude Code wrote only their SMILES); they are unconfirmed. T6 to T12 come from specific textbook problems. No graded student work has been tested.
- **Stereochemistry is not checked**, nor are kinetics or yields.
- **AC6 and AC7 are not built.** They need reasoning about chemistry that rules over SMILES cannot do. Open issue: [#8](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/8).
- **Input is typed SMILES and text.** There is no drawing input.

## How to run

From a fresh clone (macOS/Linux, Python 3.9 or newer). No API key or environment variables are needed. The repository is public in the course organization `vanderbilt-ai-studies`, so no GitHub account is needed to clone it.

```bash
git clone https://github.com/vanderbilt-ai-studies/ai1010-final-project.git
cd ai1010-final-project
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/run_all.py
```

`run_all.py` runs all 22 cases and prints expected vs actual for each; it writes nothing. Other commands:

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
- `tests/cases/`: 22 mechanism cases with expected outcomes and sources (format in `tests/README.md`)
- `results/SUMMARY.md`: one table of all 22 cases from a single run, linking each result file
- `results/`: every earlier run is kept too, including the BLOCKED runs of the removed AI check (`*_full*.md`)
- `results/EVALUATION.md`: criteria E1–E10 against their standards and two baselines, with a verdict
- GitHub issues: decisions (#1, #2), a fixed failure with before/after runs (#3), the dropped AI check (#4), the evaluation plan (#5), the T4 hint fix with before/after runs (#6), and E3/T17 fixed through an issue written before the work, with before/after runs ([#7](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/7)), and E4 with T13–T18 confirmation, left open on purpose ([#8](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/8)), and the valence-hint rewording from my hint review, with before/after runs ([#9](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/9))
- `docs/agent_instructions.md`: every instruction I gave the agent on 2026-12-01, in full and word for word from the session transcript, with times and the commits each led to (how the build was directed before issues took over on 2026-12-10)
- `docs/decision_record.md`: my instructions to the agent, quoted word for word from the session transcript with times, next to the commits and issues they led to
- `docs/meeting_prep.md`: one-page summary of the project, decisions, numbers, and weak spots

**Proposal timing.** The proposal (this README, with SPEC.md and CLAUDE.md) was first committed on 2026-12-01 (`e9c59d9`), after the November 20 proposal deadline. There is no earlier version in this repository.

**Board entry and consult.** The project board entry ("Orgo Mechanism Checker", repository link in Full Details) was submitted on 2026-12-01; as of 2026-12-10 it still shows "Awaiting review". I did not hold a project consult. I missed the sign-up, then emailed the TA twice to ask for a meeting and received no answer, so I completed the project without the consult. My professor later told me directly that this was fine. The emails and that permission are not recorded in this repository.

## Data notice

The checker runs entirely on your computer. It reads the case file you give it, prints its report, and (only with `run_all.py --record`) writes result files into `results/` in this folder. It sends nothing to any outside service and makes no network calls. The one exception is the optional developer script `scripts/check_names.py`, which sends the test-case SMILES (no user data) to PubChem; what PubChem logs is not known to me. Installing dependencies with `pip` downloads packages from PyPI, which is subject to PyPI's own policies.

## AI use and disclosure

This project was built with Claude Code (Anthropic's coding agent). It ran the Claude Opus 5.5 model for all work except the first commit (`e9c59d9`: proposal, spec and agent instructions), which was made with Claude Sonnet 5.5, as its Co-Authored-By line shows. I also used a separate Claude chat, in parallel, to draft some of my longer instructions to Claude Code; I pasted them myself and decided what to send (quoted in [`docs/decision_record.md`](docs/decision_record.md)). I did not record which Claude model that chat used, and it did not touch the repository. The AI wrote and ran the code, drafted the specification changes and test cases I asked for, and recorded results. I made the decisions: the scope, the check order, scope check first, and dropping the API-based check. I chose the textbook problems for T6 to T12 and checked the chemistry I could verify myself.

- **Textbook:** Klein & Starkey, *Organic Chemistry*, 5e (Wiley 2025, read on Kortext). The section titles and page ranges cited in T1–T5 were checked against the publisher's table of contents. The key molecules of T1–T19 (31 SMILES; T20–T22 were added later and are not in this check) were checked against PubChem names ([`results/2026-12-10_compound_names.md`](results/2026-12-10_compound_names.md); the first check, [`results/2026-12-01_compound_names.md`](results/2026-12-01_compound_names.md), covered only T6–T14). Why each source was chosen and what was checked is in SPEC.md, "Sources". T6 to T12 come from specific problems and solutions in it, are cited in each case file, and are marked `source.status: confirmed`.
- **AI-written cases:** T1 to T5 were drafted by Claude Code as standard SN1/SN2/E1 problems with deliberate errors. They cite a textbook section (7.3 or 7.9). I checked each one against that section on 2026-12-10 (correct mechanism as the book draws it; the error is really wrong and is the first wrong step) and marked them `confirmed` ([checklist](docs/textbook_check_T1-T5.md)). T13 to T19 were written by Claude Code as deliberate test cases, are not from the textbook, and are `unconfirmed` (T19 was added for #7).
- **My error cases:** T20 to T22 are three wrong mechanisms (neutral oxonium oxygen, five-bond carbon, a lost hydrogen) that I gave the agent on 2026-12-10. T20 and T22 come from my course notes, with comments from my TA; I did not record where T21 came from. Claude Code turned my step descriptions into SMILES.
- **At run time** the checker uses no AI. Every verdict comes from code (RDKit, the keyword screen and the no-charge screen).
- **Validation record:** `tests/` (unit tests and case files) and `results/` (`SUMMARY.md` plus every raw run). Changes made after reviewing results: T13 was moved off the T12 substrate because skipping that shift is not an error; T18's radical-rule conflict led to the scope screen (issue #3); the API-based check was dropped (issue #4).
- **Credits:** RDKit (cheminformatics: SMILES parsing, valence and charge), PyYAML, pytest, PubChem (NIH; used only by `scripts/check_names.py` to check case SMILES), and the Wiley table of contents for the textbook.
