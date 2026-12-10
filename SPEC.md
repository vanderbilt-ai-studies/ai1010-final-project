# SPEC: Orgo Mechanism Checker

Working document. Every revision should link the issue, result, or consult decision that caused it (see Change log).

## User and need

**User:** a student in a first-year organic chemistry course.
**Need:** feedback on *where* a mechanism they worked out goes wrong, not just that it is wrong.
**Success looks like:** the student reads the feedback on their first wrong step, understands the rule they broke, and can fix it without being shown the full answer.

## Intended behavior

**This version is rule-based.** Every check is code (RDKit, a keyword screen and a no-charge screen). There is no AI or API call at run time, and no API key or environment variable is needed. Checks that need chemical reasoning (AC6, AC7) are not built in this version; see Stretch goals.

1. **Input.** The student provides:
   - starting material(s) and reagents/conditions, as text or SMILES
   - an ordered list of mechanism steps, each with the resulting species (SMILES) and a short description of the arrows (e.g., "lone pair on O attacks carbonyl C")
2. **Scope check, before any step is checked (code).** If the conditions or the student's arrow descriptions name a radical or pericyclic mechanism (for example light/hν, peroxide, AIBN, homolysis, radical, cycloaddition, Diels-Alder), the tool answers **unsure** ("out of scope") and checks no steps. It has two parts, both code:
   - **Keyword screen:** catches mechanisms the student describes in those words.
   - **No-charge screen** (structural, added for [#7](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/7)): every mechanism in scope is polar, so electrons flow from an electron-rich site to an electron-poor one and some step has a charged species. If the species change from the starting mixture to a step and **no atom carries a formal charge** on either side, nothing polar happened in that step: the tool answers **unsure** ("no charged species: looks like a pericyclic or radical step"). It does not read the student's words, so it also catches out-of-scope steps that don't name themselves (T17, T19).
   - **Known cost:** a student who leaves out every charge in a polar step that also balances gets "unsure" instead of a charge or radical error. Anything both screens miss goes on to the per-step checks.
3. **Checks, run per step, in order (all code):** atoms balance, charge balances, no impossible valences, no unexpected radicals.
     - Each step is compared to the **previous** step (step 1 is compared to the starting mixture), not to the starting mixture.
     - The checks run in a fixed order: atom balance, charge balance, valence, unexpected radical. Only the **first** rule that fails is reported at the first failing step.
     - An unexpected radical (an unpaired electron) counts as an error, because all mechanisms in scope are ionic (polar).
   - **Not checked in this version:** whether the arrow pushing makes chemical sense (nucleophile/electrophile roles, leaving group quality, carbocation stability and rearrangements, proton transfer logic). A step that is balanced and has valid valences passes even if the chemistry is wrong.
4. **Output.** Stop at the **first** failing step. Say which step, which rule was broken, and a hint toward the fix. Do **not** print the full correct mechanism unless the student asks for it. Hints describe atoms in words a student can find on their drawing (element, charge, what it is bonded to), not as SMILES.
5. **If every step passes,** say so and list which checks ran. Do not say the mechanism is "correct" beyond what the checks cover: a pass means "balanced, valid valences, no unexpected radicals", not "chemically right".
6. **If the tool is unsure,** say it is unsure and which part it could not verify.

## Inputs, sources, assumptions, environment

- Input format: typed text and SMILES (drawing input is a stretch goal, not required).
- Chemistry coverage (initial): SN1, SN2, E1, E2, acid/base proton transfer, carbonyl addition, electrophilic addition to alkenes. Anything else is out of scope until added here. Not every listed type is tested yet: there is no correct-mechanism case for proton transfer (T15 is a proton-transfer error the checker cannot catch) and no case at all for carbonyl addition, so no false-alarm claim is made for those two.
- Assumes the student's starting material and conditions are entered correctly.
- Test cases come from three kinds of source, and each case in `tests/` records which. T6–T12 are textbook worked solutions (Klein & Starkey 5e), so their reference answer comes from the book. T1–T5 and T13–T19 were written by the AI as deliberate errors or scope tests; their expected answers are the AI's. T1–T5 were checked by me against the cited textbook sections on 2026-12-10 and are `confirmed`; T13–T19 are still `unconfirmed`. T20–T22 are three wrong mechanisms I gave the agent on 2026-12-10 (T20 and T22 from my course notes, with comments from my TA; I did not record where T21 came from); the agent only turned my step descriptions into SMILES, and they are `unconfirmed`. No real student work has been tested (assumption: these errors resemble real ones).

### Sources: why each was chosen and what was checked

| Source | Why it was chosen | What was checked | Still missing or assumed |
|---|---|---|---|
| Textbook: Klein & Starkey, *Organic Chemistry* 5e (Wiley 2025, ISBN 978-1-394-18937-3), read on Kortext | It is my course textbook, so its problems are the realistic tasks a student would check | Identity: the section titles Raphael gave for 7.3 and 7.9 match the publisher's table of contents exactly, which also gives 7.3 pp. 335–342 and 7.9 pp. 361–370. Content: T6–T12 come from the cited problems and solutions, taken by Raphael | The AI could not open the book. It has not seen the drawings for T6–T12, so whether T10/T11's starting materials match the drawings rests on Raphael's reading (**assumption**) |
| RDKit 2025.9.2 | Standard open-source cheminformatics library. It parses SMILES and knows charges, hydrogens and allowed valences, so the rule checks are code, not judgement (CLAUDE.md rule 5) | It caught the five-bond carbon in T4 and accepted all 16 SMILES in `results/2026-12-01_compound_names.md`. Its valence rules allow O²⁻ (T15), which is noted in the case | RDKit's valence rules are taken as correct (**assumption**) |
| PubChem (NIH) | Independent public database, used to check that each SMILES is the compound the case names | `results/2026-12-01_compound_names.md`: 16 key molecules from T6–T14. 13 names are identical, 2 are synonyms, and 1 (the T6 sulfate with R = CH3) is not in PubChem, so its formula was checked with RDKit. `results/2026-12-10_compound_names.md` adds the key molecules of T1–T5 and T15–T19 (31 in all); all 15 new ones match by name | It checks the SMILES, not the book |
| Claude Code (AI) | Wrote the checker and the AI-written cases | T1–T5 and T13–T19 were written by the AI, and their chemistry was re-checked by the AI (results files and issue #3) | T1–T5 confirmed by me against §7.3/§7.9 on 2026-12-10 ([checklist](docs/textbook_check_T1-T5.md)); page numbers not recorded. T13–T19 are still `unconfirmed` (**assumption** that they are chemically right) |

## Boundaries (what it will not do)

- It does not give a full worked answer by default.
- It does not claim to verify stereochemistry, kinetics, or yields (unless added to this spec with tests).
- It does not read hand-drawn images in the first version.
- It is a study aid and is not a substitute for a professor, TA, or textbook.

## Acceptance criteria

Each criterion is an observable check, linked to cases in `tests/`.

| ID | Criterion | Test cases |
|---|---|---|
| AC1 | Detects an atom-count mismatch at the step where it happens | T1, T2, T22 |
| AC2 | Detects a charge-balance error at the step where it happens | T3, T20 |
| AC3 | Flags an impossible valence (e.g., 5 bonds to carbon) | T4, T21 |
| AC4 | Stops at the **first** wrong step, even if later steps are also wrong | T5 |
| AC5 | Accepts a correct SN2, SN1, E1, E2, or electrophilic-addition-to-alkene mechanism without false alarms | T6 to T12 (T9 is electrophilic addition; T12 is SN1 with a correct hydride shift), T14 |
| AC6 | Flags a missed carbocation rearrangement in an SN1/E1 case | **Not built in this version:** it needs reasoning that the rule-based checks cannot do. T13 is kept as a documented known gap (T14 and T12 are correct-shift controls) |
| AC7 | Flags an arrow from the wrong nucleophile/electrophile (reversed roles) | **Not built in this version:** it needs reasoning that the rule-based checks cannot do. T15, T16 are kept as documented known gaps |
| AC8 | Says "unsure" instead of guessing on out-of-scope input | Keyword screen: T18. No-charge screen ([#7](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/7)): T17 (Diels-Alder) and T19 ([3,3] rearrangement), neither of which names itself. Other out-of-scope chemistry that has charged steps (for example a cationic rearrangement outside the listed types) is still not caught |
| AC9 | Does not reveal the full correct mechanism unless asked | all failing cases |

Case template (`tests/`): name, source, starting material, conditions, student mechanism steps, expected first-failing step (or "none"), expected rule broken.

## Evaluation (how we judge results)

Planned and tracked in [#5](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/5). The criteria and standards below were committed **before** the evaluation run they judge (`results/EVALUATION.md`). The earlier runs (`results/SUMMARY.md`, commit dbfd6c1) came before any standards existed and are kept as they were.

### The seven questions

1. **Who is it for?** A first-year organic chemistry student checking their own mechanism, usually alone and without a TA (see User and need).
2. **What should it do?** Find the first step that breaks a rule, name the rule, and give a hint without giving away the answer. Say "unsure" when the chemistry is outside what it covers.
3. **What does a good result look like?** On a wrong mechanism, it flags the exact step where the error happens, names the right rule, and the hint points at what to fix (e.g. "total charge goes from 0 to +1 at step 1"). On a correct mechanism, it raises no alarm. On out-of-scope chemistry, it says unsure.
4. **What does good enough mean?** The standards in the table below. In short: every rule-detectable error is located exactly, no false alarm on any correct textbook mechanism, no hint leaks the answer, and feedback comes back in under 2 seconds.
5. **What will we look at, and compare with what?** The checker's verdict on each case in `tests/cases/` (step, rule, verdict), compared with the expected result in the case file. Two baselines run on the same cases: (a) **answer-key check**: what a student can do today, which is compare only their final answer with the key. In code, the same rules are applied to the starting mixture vs the last step only. (b) **always "pass"**: a checker that approves everything, to show what a score means.
6. **A result that looks good but isn't:** a "pass" on T13, T15, or T16. Every step is balanced, so the checker passes them, but the chemistry is wrong. A student could read "pass" as "correct", which is why the pass message says only which checks ran (Intended behavior 5).
7. **A score that could mislead:** "19 of 22 match" (16 of 19 before T20–T22, 14 of 18 before T19) includes 8 cases whose expected result is "pass", so a checker that approves everything already scores 8/22. Also, T1–T5 and T13–T19 were written by the same AI that wrote the checker, so a match there is weaker evidence than a match on the textbook cases T6–T12.

### Criteria, standards, and graders

| ID | Criterion | Source | Standard (pass/fail) | Grader | Cases |
|---|---|---|---|---|---|
| E1 | Locates the first rule-breaking step | User need: students need *where* it went wrong (User and need); AC1–AC4 | 100% of rule-detectable error cases flagged at exactly the expected step **and** with the expected rule | Code (`scripts/run_all.py` compares with the case file) | T1–T5, T20–T22 |
| E2 | No false alarms on correct mechanisms | User: a false alarm teaches a wrong rule; expert: these are textbook solutions; AC5 | 0 false alarms: 100% of correct cases return pass | Code | T6–T12 (textbook), T14 |
| E3 | Says "unsure" on out-of-scope chemistry instead of guessing | The thing: a rule checker cannot judge chemistry it does not cover; AC8 | 100% of out-of-scope cases return unsure | Code | T17, T18, T19 (T19 added for #7; the standard is unchanged) |
| E4 | Catches errors that are balanced but chemically wrong | Expert (course): skipped rearrangements and reversed roles are common exam errors; AC6, AC7 | 100% of these cases flagged at the expected step. **Not built in this version, so expected to fail** | Code | T13, T15, T16 |
| E5 | Hint does not give away the answer | User/teaching value; AC9 | No failure message contains any species SMILES from a later step, or text from the case's reference mechanism | Code (string check over every failure message) | every case that fails |
| E6 | Hint is usable | User: the student has to know where to look | Every failure message names the step number and the rule in plain words (code check). Whether the wording is clear to a student can only be judged by a person | Code + person (Raphael: done 2026-12-01, see [#6](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/6)) | every case that fails |
| E7 | Same input, same verdict | The thing: a checker that changes its answer cannot be trusted | 100% identical JSON output across 2 runs of every case | Code | T1–T22 |
| E8 | Fast enough for self-study | User: quick feedback while working a problem set | Each case returns in under 2 s on a laptop (wall clock, including Python start-up) | Code (timing) | T1–T22 |
| E9 | No cost or account needed | User: a student at 11 PM has no API key | $0 per check; runs from a fresh clone with the commands in README "How to run", no keys or environment variables | Person/agent: fresh-clone run, output recorded | – |
| E10 | Adds value over the answer-key baseline | The thing: the tool must do something the student cannot already do | Locates the error step in more of T1–T5 and T20–T22 than the answer-key baseline, and the baseline misses at least the cases where only an intermediate step is wrong | Code (baseline in `scripts/evaluate.py`) | T1–T22 |

**Weighing.** E2 (no false alarms) and E5 (no answer leak) count most: a tool that calls a correct textbook mechanism wrong, or hands over the answer, does harm. E1 is next. E4 is a known gap in this version and is reported as a failure, not dropped. E8 and E9 matter to the user, but only as thresholds.

**Repeat runs.** The checker is deterministic (no model, no randomness), so E7 checks this with two runs instead of averaging over many.

### Rules for results

- A result counts only if its file records: the input, the commit it ran against, and the raw output.
- Score = cases where the tool's verdict matches the expected verdict, reported with the failures listed, not just the pass rate.
- Failed and blocked cases stay in `results/` and are written up in a GitHub issue (what was tried, what happened, what was learned).
- A passing run does not prove the tool is right. Compare against the textbook answer, and spot-check explanations myself.
- Standards are not lowered after results are seen. Case files are not edited to make a case pass.

## Stretch goals (kept visible, not quietly dropped)

- Image input of a hand-drawn mechanism
- Stereochemistry checks
- Competing-pathway reasoning (SN2 vs. E2 given conditions)
- AI-based reasoned check of each step (AC6 missed rearrangements, AC7 reversed roles, better AC8 scope judgement). A version calling the Anthropic API was built and unit-tested (commit 5a3fa95) but never run against the API, and was removed from this version (see Change log). Cases T13 to T17 are ready for it.

## Open questions

- ~~Which chapters/problem sets will `tests/` cases come from?~~ Answered: textbook problems and their solutions for T6–T12 (Chapter 7 for T6–T8 and T10–T12; Chapter 8, Problem 8.99, for T9), cited in each case; error cases were written by the AI (see Inputs above). Still open: wrong mechanisms from real homework, which would make E1 a stronger test.
- ~~Best input format for arrows?~~ Decided for this version: each step gives the SMILES of everything present after it plus a short typed description of the arrows. Only the SMILES are checked; the arrow text is read only by the scope screen. Drawn arrows stay a stretch goal (drawing input).
- How reliable would an AI reasoned check be by itself, compared to with the rule-based checks first? (Not answered: the reasoned check was never run; see #4.)

## Change log

| Date | Change | Caused by |
|---|---|---|
| 2026-12-01 | Initial draft | Project start |
| 2026-12-01 | Each step is compared to the previous step, not the starting mixture | [#2](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/2): T5 only tests AC4 with previous-step comparison |
| 2026-12-01 | Checks run in a fixed order (atoms, charge, valence, unexpected radical); only the first failing rule at the first failing step is reported | [#2](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/2): T3/T5 break more than one rule in one step |
| 2026-12-01 | An unexpected radical in an ionic mechanism counts as an error | [#2](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/2): T3/T5 encode a forgotten charge as a radical |
| 2026-12-01 | Added electrophilic addition to alkenes to Chemistry coverage | Textbook (Organic Chemistry, 5e) Problem 8.99 is a worked electrophilic-addition mechanism, used as test case T9 |
| 2026-12-01 | AC table, Test cases column only: AC5 now lists T6 to T12; AC6, AC7, AC8 marked "not written yet". Criterion wording unchanged | The textbook-sourced T10 to T12 are correct mechanisms (AC5), so the IDs the draft table had reserved for AC6 to AC8 are now used |
| 2026-12-01 | AC5 wording now includes electrophilic addition to alkenes | T9 (textbook Problem 8.99) is an electrophilic addition listed under AC5, but AC5 only named SN2/SN1/E1/E2; coverage was already widened to include it |
| 2026-12-01 | AC6 to AC8 test cases assigned (T13 to T18) | New AI-written cases; T13 uses 2-bromo-3-methylbutane because on the T12 substrate skipping the shift is not an error (tertiary to tertiary) |
| 2026-12-01 | Specified the reasoned check: runs only after deterministic checks pass; student input only; pass/fail/unsure with a rule list; blocked without an API key | Building the reasoned check for AC6 to AC8 (T13 to T18): spec in 306e95e, code in 5a3fa95. Later removed when the API key was dropped ([#4](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/4), 04d489b, e0d8b4e) |
| 2026-12-01 | Added a code scope check before the per-step checks: radical/pericyclic keywords in conditions or arrows give unsure | [#3](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/3): the radical rule called an out-of-scope radical mechanism (T18) an error instead of unsure (AC8). Raphael chose "scope check first". The keyword list was checked against T1 to T18 and matches only T18, which Claude wrote, so it is not yet tested on independent input |
| 2026-12-01 | Scope of this version changed to a rule-based checker (atoms, charge, valence, unexpected radicals, out-of-scope keyword screen). AC6 and AC7 marked "not built in this version"; AC8 marked partly covered (T18). T13 to T17 kept unchanged as documented known gaps. AI reasoned check moved to Stretch goals | Raphael decided not to use an API key; the reasoned check could never run, so every case that needed it was blocked ([#4](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/4), closed as dropped by choice) |
| 2026-12-01 | Removed `orgo_checker/reasoned.py`, the `--checks full` mode, and the `anthropic` dependency instead of keeping them as an optional mode | An optional mode that cannot be tested without a key would make the project harder to run and explain. The code stays in git history (commit 5a3fa95); earlier `*_full*.md` results stay in `results/` |
| 2026-12-01 | Added the Evaluation section: the seven questions, criteria E1–E10 with sources, standards, graders, two baselines (answer-key check, always-pass), weighing. Committed before the evaluation run | [#5](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/5): SPEC had no standards or baseline (rubric items 5–7) |
| 2026-12-01 | Added a Sources table: why each source was chosen, what was checked, what is assumed. T1–T5 citations now carry page ranges | [#5](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/5): source judgment. Publisher TOC check and `results/2026-12-01_compound_names.md` |
| 2026-12-01 | E6 person part done: Raphael read the five failure messages, accepted four, and had the valence hint (T4) reworded to drop RDKit's raw text. Standard unchanged | [#6](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/6); before `results/2026-12-01_T4_deterministic_run3.md` (dbfd6c1), after `results/2026-12-01_T4_deterministic_run4.md` (3332750) |
| 2026-12-01 | Repository moved from a personal account (`raphaelreins07-hash`) to the course organization `vanderbilt-ai-studies`. Links updated; GitHub redirects the old ones. Commits, issues and their dates are unchanged. Result files keep the old address as it was recorded | Course instructions (Brightspace, Nov 12): the project repository must be a private repo in `vanderbilt-ai-studies` that the course team can read. Making it private needs an org owner, because the transfer removed admin rights |
| 2026-12-10 | Sources line now says which cases come from the textbook and which were written by the AI (it said all reference answers came from the book). Open questions updated to what was decided | Independent rubric review on 2026-12-10 found both out of date; no behavior change |
| 2026-12-10 | Open questions: T9 is from Chapter 8, not 7. Coverage list now says proton transfer and carbonyl addition have no correct-mechanism case, so E2's no-false-alarm result does not cover them | Second independent rubric review on 2026-12-10; no behavior change |
| 2026-12-10 | T1–T5 marked `confirmed`: Raphael checked each against the cited section (§7.3 or §7.9). No expected result changed | [`docs/textbook_check_T1-T5.md`](docs/textbook_check_T1-T5.md); source gap found by the independent rubric reviews |
| 2026-12-10 | Repository stays public in `vanderbilt-ai-studies` (it was not made private) | My decision. The final submission instructions (Brightspace, Dec 10) require the repository to be in the organization; the course team can read it |
| 2026-12-10 | Opened [#7](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/7) (E3: T17 not caught) and [#8](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/8) (E4: T13, T15, T16; confirm T13–T18) with goals, acceptance criteria, boundaries and stop rules. Both stay open (at the time; #7 was later closed by `ada7dd0` after the fix) as recorded limits | Third independent rubric review: unresolved failures had no open issue (CLAUDE.md rule 4) |
| 2026-12-10 | Scope check gains a structural no-charge screen: a step whose species changed but where no atom carries a formal charge before or after gives unsure. T19 added to AC8 and E3 (E3 standard unchanged: 100% of out-of-scope cases) | [#7](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/7): T17 passed because the keyword screen only reads words. T19 was written and its before result recorded (`results/2026-12-10_T19_deterministic.md`, T17: `results/2026-12-10_T17_deterministic_run2.md`) before this change |
| 2026-12-10 | Case lists and counts updated for T19 (E7, E8, sources, misleading-score answer). PubChem check extended to every case's key molecules | Fifth independent rubric review: case lists lagged T19, and the README said every case SMILES was checked when the first check covered only T6–T14 |
| 2026-12-10 | Added T20–T22 (rule-breaking errors I supplied: neutral oxonium O, five-bond carbon, lost H) to AC1–AC3, E1 and E10. Standards unchanged | Rubric reviews: every error case had been written by the agent. Expected answers were written into the case files before the checker was run on them |
| 2026-12-10 | E6 person part extended to T20–T22: Raphael kept the T20 and T22 hints; the valence hint (T4, T21) now describes the overfull atom in words instead of SMILES. Standard unchanged | [#9](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/9), [hint review](docs/hint_review_T20-T22.md) |
