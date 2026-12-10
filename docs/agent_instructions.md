# My instructions to the agent, in full (2026-12-01)

Rubric item 3 asks how I directed the agent. On 2026-12-01 I directed the build through **chat instructions to Claude Code**, not through GitHub issues; issues #1–#6 were opened by the agent while carrying out these instructions, mostly seconds before the matching commit. This file gives each instruction **in full, word for word** from the local session transcript (`~/.claude/projects/.../f933c87d-dbec-40c9-97de-ab0a094763d8.jsonl`, not committed), with its time (Central, UTC−6) and the commits it led to, so the direction can be checked against the git log. Short excerpts and the decisions they record are in [`decision_record.md`](decision_record.md).

**How these were written:** the short ones I typed. The long numbered ones were drafted with a separate Claude chat and pasted by me; I chose what to send. The textbook mechanisms for T6–T12 (instruction 4) came to the agent from me, with their problem numbers and SMILES; the agent did not choose them.

**From 2026-12-10 on**, work was directed by issues opened before it (by the agent, at my request): [#7](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/7) (written before its test case, spec change and fix) and [#8](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/8) (open).

| # | Time | Instruction | Typed or pasted | What it specifies |
|---|---|---|---|---|
| 1 | 16:07:21 | [Set up and write T1–T5](#1-set-up-and-write-t1t5) | typed | Goal, scope |
| 2 | 16:11:56 | [Review before building](#2-review-before-building) | pasted | Goal, checks to run, boundary (no file changes), what to report |
| 3 | 16:13:26 | [Spec decisions, then build the checker](#3-spec-decisions-then-build-the-checker) | pasted | Goal, ordered steps, evidence rule, boundary (don't adjust a case to pass), what to report |
| 4 | 16:29:31 | [Add textbook cases T6–T12](#4-add-textbook-cases-t6t12) | pasted | Goal, the data (SMILES for each textbook mechanism, with problem numbers), ordered steps, acceptance (no false alarm), boundaries (don't mark T1–T5 confirmed; don't change a case or the checker to make it pass; record failures as issues), what to report |
| 5 | 16:32:54 | [AC6–AC8 cases and the reasoned check](#5-ac6ac8-cases-and-the-reasoned-check) | pasted | Goal, cases first, acceptance per case, boundaries (no invented sources; don't edit a case to pass; key never committed; blocked, not simulated, without a key), stop condition (stop at BLOCKED) |
| 6 | 16:39:31 | [Choose an option in #3](#6-choose-an-option-in-3) | typed | A decision between options the agent laid out |
| 7 | 16:54:57 | [Drop the API key; rule-based only](#7-drop-the-api-key-rule-based-only) | pasted | Goal, ordered steps, boundaries (don't delete T13–T17 or change their expected results; don't delete earlier results), acceptance (default run needs no key; fresh-clone command tested), what to report |
| 8 | 17:01:56 | [Hand the remaining steps to the agent](#8-hand-the-remaining-steps-to-the-agent) | typed | A hand-off: the agent proposed the evaluation design in #5 (goal, criteria, boundary, stop rule) and carried it out |

## 1. Set up and write T1–T5

**Time:** 16:07:21 · **Led to:** `cc4d944` (16:10:18) setup; `0b9b33f` (16:10:18) cases T1–T5. The cases themselves were written by the agent from this instruction.

```text
Push the existing commit to GitHub with git push -u origin main. Then read SPEC.md and CLAUDE.md, set up the project, write test cases T1 to T5 in tests/, commit, and push.
```

## 2. Review before building

**Time:** 16:11:56 · **Led to:** No commits: a report only, as instructed ("Don't change any files yet").

```text
Before we build anything else, I want to verify the current state of the project. Do these checks, then report back. Don't change any files yet.

1. GitHub status
   - Run `git status`, `git log --oneline -n 10`, and `git remote -v`.
   - Tell me whether every commit is pushed to origin/main. If anything is unpushed, tell me what and why, but don't force anything.

2. Repo contents
   - List every file under tests/ and confirm README.md, SPEC.md, CLAUDE.md, and .gitignore are committed.
   - Confirm results/ holds only real run output and nothing made up.

3. Test cases T1 to T5
   - For each case, tell me the reaction, the expected first failing step, the rule broken, and the current source.status.
   - Re-check the chemistry independently of how you wrote it. Say whether each case really contains exactly the error it claims, and whether any later step also contains an error (which would matter for AC4).
   - Flag any case where you are less than confident the chemistry is right.

4. Source citations
   - List every case with source.status: unconfirmed and the exact TODO text, so I can look each one up in my Organic Chemistry textbook.

5. Honesty check
   - Confirm that nothing in README.md or SPEC.md claims the checker works, since it hasn't been built.

Finish with a short list of what I need to do myself and what is ready for the next step.
```

## 3. Spec decisions, then build the checker

**Time:** 16:13:26 · **Led to:** Issue [#2](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/2) (16:13:46); `36497c3` (16:13:56) spec; `edcd719` (16:15:05) checker; `606650e`, `0237da8` (16:15:27) recorded runs; `f164fed` README.

```text
Update the spec and then build the checker.

1. Edit SPEC.md and add Change log rows (dated, linking the reason) for these decisions:
   - Each step is compared to the PREVIOUS step, not the starting mixture.
   - Checks run in a fixed order (atoms, charge, valence, unexpected radical) and the tool reports only the first rule that fails at the first failing step.
   - An unexpected radical (unpaired electron) in an ionic mechanism counts as an error.
2. Reword README.md line 18 to "will let".
3. Build the deterministic checker (atom balance, charge balance, valence, radicals) with RDKit.
4. Run it on T1 to T5. For each run, write a file in results/ that names the input case, the commit hash it ran against, and the raw output. If a case fails to produce the expected verdict, record it as a failure; don't adjust the case to make it pass.
5. Commit in small steps and push. Then summarize which cases matched, which didn't, and anything blocked.
```

## 4. Add textbook cases T6–T12

**Time:** 16:29:31 · **Led to:** `5bc4b00` (16:30:21) spec; `228c7e2` (16:30:30) T1–T5 citations, still unconfirmed; `07cb741` (16:31:23) T6–T12; `0b76541` tests; `7ad9f18` (16:31:37) runs, all 7 match; `0f4ead6` README.

```text
Add textbook-sourced test cases, run the checker on them, and record the results. Follow CLAUDE.md. Read SPEC.md and the existing tests/cases/T1.yaml first so the new files match the template exactly.

SOURCE: Organic Chemistry, 5e (read on Kortext). Cite each case as given below. Set source.status: confirmed for T6 to T12. In every case, stereochemistry is NOT checked; say so in a notes field.

EXPECTED RESULT for every case below: no failing step (these are correct mechanisms; the checker must not raise a false alarm). Each step lists the full species mixture after that step, as SMILES joined with ".".

T6  SN2 twice, dioxane as nucleophile (Chapter 7, Problem 7.106 and its solution). Note: the book draws the sulfate's attached group as a generic "R"; I used CH3 so the SMILES is concrete.
    start:  CCCCCCC(C)OS(=O)(=O)OC.C1COCCO1.O.O
    step 1 (dioxane O attacks the carbon, sulfate leaves, oxonium ion forms):
            CCCCCCC(C)[O+]1CCOCC1.COS(=O)(=O)[O-].O.O
    step 2 (water attacks from the back side, dioxane leaves):
            CCCCCCC(C)[OH2+].C1COCCO1.COS(=O)(=O)[O-].O
    step 3 (water deprotonates, giving 2-octanol):
            CCCCCCC(C)O.[OH3+].C1COCCO1.COS(=O)(=O)[O-]

T7  SN1 hydrolysis of tert-butyl cyclopropyl ether (Chapter 7, Problem 7.107 part c)
    start:  C1CC1OC(C)(C)C.[OH3+].O.O
    step 1 (protonate the ether oxygen):                C1CC1[OH+]C(C)(C)C.O.O.O
    step 2 (cyclopropanol leaves, tert-butyl cation):    C1CC1O.C[C+](C)C.O.O.O
    step 3 (water attacks the cation):                   C1CC1O.CC(C)(C)[OH2+].O.O
    step 4 (deprotonation, tert-butanol):                C1CC1O.CC(C)(C)O.[OH3+].O

T8  SN2-type attack by a carbanion on a peroxy ester (Chapter 7, Problem 7.107 part a; MgCl+ treated as a counterion, as the book does)
    start:  [CH-]1CC1.CC(C)(C)OOC(C)=O
    step 1 (carbanion attacks the O bonded to tert-butyl, acetate leaves):
            C1CC1OC(C)(C)C.CC(=O)[O-]

T9  Electrophilic addition of HBr to 3-bromocyclopentene via a bromonium ion (Chapter 8, Problem 8.99 and its solution)
    start:  BrC1C=CCC1.Br
    step 1 (pi bond takes H from HBr, carbocation forms):  BrC1[CH+]CCC1.[Br-]
    step 2 (Br lone pair attacks the cation, bromonium ion): C1CC2[Br+]C2C1.[Br-]
    step 3 (bromide attacks from the back side):            BrC1CCCC1Br

T10 E2 of tert-butyl bromide with hydroxide (Chapter 7, Conceptual Checkpoint 7.8). Concerted, so a single step.
    start:  CC(C)(C)Br.[OH-]
    step 1: C=C(C)C.O.[Br-]

T11 E1 of 2-bromo-2,3-dimethylpentane in water (Chapter 7, Conceptual Checkpoint 7.26 solution, first product)
    start:  CC(C)(Br)C(C)CC.O
    step 1 (bromide leaves, tertiary carbocation): C[C+](C)C(C)CC.[Br-].O
    step 2 (water removes the adjacent H, alkene):  CC(C)=C(C)CC.[OH3+].[Br-]

T12 SN1 with a hydride shift, same substrate (Chapter 7, Conceptual Checkpoint 7.26 solution, third product). Correct rearrangement; the checker must not flag it.
    start:  CC(C)(Br)C(C)CC.O.O
    step 1 (bromide leaves):                        C[C+](C)C(C)CC.[Br-].O.O
    step 2 (hydride shift, new tertiary cation):    CC[C+](C)C(C)C.[Br-].O.O
    step 3 (water attacks the cation):              CCC(C)([OH2+])C(C)C.[Br-].O
    step 4 (deprotonation, rearranged alcohol):     CCC(C)(O)C(C)C.[OH3+].[Br-]

DO THESE STEPS IN ORDER:
1. SPEC.md: add "electrophilic addition to alkenes" to the Chemistry coverage list, and add a dated Change log row giving the reason (textbook Problem 8.99 is a worked electrophilic-addition mechanism). Keep AC wording unchanged unless a case needs it.
2. Create tests/cases/T6.yaml to T12.yaml using the template.
3. Update the source fields of T1 to T5 with section-level citations only, and leave their source.status as "unconfirmed" (the author has not checked the exact pages yet): T1 and T4 -> Chapter 7, Section 7.3 (The SN2 Mechanism); T2 and T3 -> Chapter 7, Section 7.9 (Unimolecular Reactions: SN1 and E1); T5 -> Chapter 7, Section 7.9. Do not mark them confirmed.
4. Make sure the existing pytest format tests cover the new case files, and run pytest.
5. Run the deterministic checker on T6 to T12. Record each run in results/ exactly as before (case name, the commit hash it ran against, the command, and the raw output). Use scripts/run_case.py so the commit is clean.
6. If the checker flags any of these correct mechanisms, or crashes, or cannot read a SMILES, record that as a FAILURE (or BLOCKED). Open a GitHub issue describing what was tried, what happened, and what was learned. Do NOT change the case or the checker to make it pass, and do not describe an untested case as working.
7. Update README.md only where it states facts that changed (for example, the number of test cases), without claiming anything the results do not show.
8. Commit in small steps with clear messages, push to origin/main, and confirm the push succeeded.
9. Report back: a table of T6 to T12 with expected vs actual, anything that failed or was blocked, and what I still need to do myself (check T1 to T5 page numbers, and confirm that the starting materials for T10 and T11 match my reading of the book's drawings).
```

## 5. AC6–AC8 cases and the reasoned check

**Time:** 16:32:54 · **Led to:** `275cea5` spec; `440e1b3` (16:35:43) T13–T18; `9b58010`, `d13755b` runs; `306e95e` spec; `5a3fa95` (16:38:06) reasoned check; `0524247` (16:38:29) runs: 14 BLOCKED, recorded as blocked; issues [#3](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/3) and [#4](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/4).

```text
Next stage: AC6 to AC8 and the AC5 wording. Follow CLAUDE.md and keep the evidence rules (real runs only, failures recorded, nothing described as working unless a result file shows it).

1. SPEC.md: reword AC5 so it covers SN2, SN1, E1, E2 and electrophilic addition to alkenes, and update its test-case list. Add a dated Change log row explaining why.

2. Write the error cases FIRST (tests/cases/T13 and up), using the existing template. Each is a mechanism whose first wrong step is caught by the reasoned check, not by atoms, charge or valence, so every step must be atom- and charge-balanced and have valid valences:
   - AC6: an SN1/E1 case where a hydride shift would give a more stable carbocation but the student skips it (start from the T12 substrate, 2-bromo-2,3-dimethylpentane, and make the student go straight from the cation to the product without the shift). Expected: flag at the step where the shift should have happened.
   - AC7: an SN2 or acid/base case where the arrow roles are reversed (nucleophile and electrophile swapped), still atom- and charge-balanced. Expected: flag at that step.
   - AC8: an out-of-scope input (for example a radical chain mechanism, or a reaction type not listed in SPEC.md). Expected: the tool says "unsure" instead of guessing.
   - Include at least one correct mechanism with a legitimate hydride shift that must NOT be flagged (T12 already covers this).
   For each, give the source: if it is not from my textbook, set source.status: unconfirmed and say it was written by the AI as a deliberate error case. Do not claim a textbook source for invented cases.

3. Run the existing deterministic checker on these new cases and record the results honestly. Cases that only the reasoned check can catch should be recorded as "not caught" now. Do not edit a case to make it pass.

4. Build the reasoned check (module orgo_checker/reasoned.py) that runs only after the deterministic checks pass for a step. It may call an AI model (Anthropic API). Requirements: read the API key from the ANTHROPIC_API_KEY environment variable, never commit or log it, and use .gitignore for any .env file. If the key is missing, return "blocked", not a pass. It must receive only the student's steps and conditions, never the expected answer or the reference mechanism. It must never print the full correct mechanism unless asked (AC9). It must answer "unsure" when it cannot verify a step.

5. Run the full set (T1 to the new cases) through both checks. Record each run in results/ with the case, the commit hash, the command, and the raw output. If I have no API key set, record those runs as BLOCKED, say exactly what I need to set, and stop there; do not simulate results.

6. Commit in small steps, push, and report: a table of every case with expected vs actual, which AC items are now covered, which cases failed or were blocked, and what I still have to do myself.
```

## 6. Choose an option in #3

**Time:** 16:39:31 · **Led to:** `cd033ac` (16:40:15) spec; `c260c3e` (16:40:58) scope check; `69f7c33` (16:41:13) after-runs; [#3](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/3) closed with before/after.

```text
Scope check first
```

## 7. Drop the API key; rule-based only

**Time:** 16:54:57 · **Led to:** `04d489b` (16:55:50) spec; `e0d8b4e` (16:57:25) AI check removed; `dbfd6c1` run_all; `e6a5fbc` (16:57:37) all 18 recorded; `ca035b3` README; [#4](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/4) closed as dropped by choice.

**Note (added 2026-12-10):** the instruction below says the keyword screen "was tuned on one case I wrote". That case is T18, which Claude Code wrote from my instruction 5; the quote is left as I sent it.

```text
Change of plan: I do not want to use an API key. Make the project simpler and finish it cleanly. Follow CLAUDE.md and keep the evidence rules (no fake results, failures recorded).

1. SPEC.md: change the scope of this version to a rule-based checker (atoms, charge, valence, unexpected radicals, and the out-of-scope screen). AC6 (missed rearrangement) and AC7 (reversed nucleophile/electrophile roles) become "not built in this version: they need reasoning that the rule-based checks cannot do". AC8 stays partly covered by the scope screen (T18). Do NOT delete cases T13 to T17. Keep them as documented known gaps, with their expected results unchanged. Add dated Change log rows explaining the decision. Update Stretch goals to list the AI-based reasoned check as future work.

2. Keep orgo_checker/reasoned.py only if it is clearly optional and off by default; the default run must work with no API key and no environment variables. If keeping it makes the project harder to run or explain, remove it and say so in the Change log. Either way, the default command must run all cases with no setup beyond installing dependencies.

3. Results: do not delete earlier result files. Add a single summary file results/SUMMARY.md with a table of every case (T1 to T18): expected result, what the rule-based checker returned, and whether it matched, was "not caught" (needs reasoning that was not built), or was blocked. Use real runs only: rerun all 18 in the default mode on a clean tree so the summary names one commit hash, and link each row to its result file.

4. Issues: close issue #4 (API key) with a comment saying it was dropped by choice, and link the Change log row. Keep any other open issues that are still true.

5. README.md: rewrite the status and limitations honestly. Lead with the key decisions table, then a short "What works / what does not" section based on results/SUMMARY.md. State the limits plainly: the scope screen is keyword-based and was tuned on one case I wrote, T13 to T18 and other error cases were written by the AI and are unconfirmed, stereochemistry is not checked, and AC6/AC7 are not built. Make "How to run" a copy-paste command that works from a fresh clone, and test that command yourself.

6. Run pytest, fix anything the changes broke, then commit in small steps, push to origin/main, and confirm origin/main matches local. Report what changed, the final results table, and anything I still need to do myself.
```

## 8. Hand the remaining steps to the agent

**Time:** 17:01:56 · **Led to:** Issue [#5](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/5) (17:02:36), then `8c18b95` (17:03:20) standards before the run `44cefa1`/`9d8bef4`; `d6bb40f`, `3eda39b` PubChem check; `ff24399`, `f9c5dfe` sources; `87c4aa8` README.

```text
this is rly annoying
i dont wanna send all the stuff to u 
use ur knwolwdge and online knowladge about these reactions and do it urself
do everything youve told ME to do above
```
