# Decision record: my instructions to the agent, from the session transcript

These are excerpts of my own messages to the coding agent (Claude Code) on 2026-12-01, copied word for word from the session transcript. The transcript is stored locally by Claude Code (`~/.claude/projects/.../f933c87d-dbec-40c9-97de-ab0a094763d8.jsonl`) and is not committed, because it also holds account details. Times are Central (UTC−6), taken from the transcript's timestamps. Each excerpt is followed by the commit or issue it led to, so the times can be compared.

I wrote the short messages myself. The longer numbered instructions were drafted with a second Claude chat and pasted by me; I chose what to send. Excerpts are shortened with "…" only. The full, unshortened text of each instruction is in [`agent_instructions.md`](agent_instructions.md).

## 1. Review before building (16:11:56)

> Before we build anything else, I want to verify the current state of the project. Do these checks, then report back. Don't change any files yet. … Re-check the chemistry independently of how you wrote it. Say whether each case really contains exactly the error it claims … Flag any case where you are less than confident the chemistry is right. … Confirm that nothing in README.md or SPEC.md claims the checker works, since it hasn't been built.

**Led to:** no file changes (a review only). This is where T1–T5 were checked before the checker existed.

## 2. Step comparison, check order, radicals (16:13:26)

> Edit SPEC.md and add Change log rows (dated, linking the reason) for these decisions:
> - Each step is compared to the PREVIOUS step, not the starting mixture.
> - Checks run in a fixed order (atoms, charge, valence, unexpected radical) and the tool reports only the first rule that fails at the first failing step.
> - An unexpected radical (unpaired electron) in an ionic mechanism counts as an error.
> … If a case fails to produce the expected verdict, record it as a failure; don't adjust the case to make it pass.

**Led to:** issue [#2](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/2) (16:13:46) and SPEC commit `36497c3` (16:13:56), then the checker `edcd719` (16:15:05).

## 3. Error cases first, and no invented sources (16:32:54)

> Write the error cases FIRST (tests/cases/T13 and up) … For each, give the source: if it is not from my textbook, set source.status: unconfirmed and say it was written by the AI as a deliberate error case. Do not claim a textbook source for invented cases. … Cases that only the reasoned check can catch should be recorded as "not caught" now. Do not edit a case to make it pass.

**Led to:** cases T13–T18 (`440e1b3`, 16:35:43), all marked `unconfirmed`. I had asked for T13 to start from the T12 substrate. The agent flagged that skipping the shift there is not an error (tertiary to tertiary) and used 2-bromo-3-methylbutane instead; I kept that correction.

## 4. Scope check first (16:39:31)

The agent reported that T18 (a correct radical mechanism) was called an error by the radical rule from decision 2, which conflicts with AC8, and opened issue [#3](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/3) with options. My answer:

> Scope check first

**Led to:** SPEC `cd033ac` (16:40:15) and the scope screen `c260c3e` (16:40:58); T18 now returns "unsure".

## 5. No API key: rule-based only, keep the failing cases (16:54:57)

> Change of plan: I do not want to use an API key. Make the project simpler and finish it cleanly. … AC6 (missed rearrangement) and AC7 (reversed nucleophile/electrophile roles) become "not built in this version: they need reasoning that the rule-based checks cannot do". … Do NOT delete cases T13 to T17. Keep them as documented known gaps, with their expected results unchanged. … Results: do not delete earlier result files. … State the limits plainly: the scope screen is keyword-based and was tuned on one case I wrote …

**Led to:** SPEC `04d489b` (16:55:50), removal of the AI check `e0d8b4e` (16:57:25), issue [#4](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/4) closed as dropped by choice. The failing cases T13, T15, T16 and T17 were kept.

## 6. Hand the remaining work to the agent (17:01:56)

> use ur knwolwdge and online knowladge about these reactions and do it urself do everything youve told ME to do above

**Led to:** the evaluation plan in issue [#5](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/5) (standards in SPEC `8c18b95` before the run at `44cefa1`). The agent proposed the criteria and standards; I approved them by asking it to go ahead.

## 7. Fix the hint I found unclear (17:11:17)

> fix the T4 hint and mark E6 done

**Led to:** issue [#6](https://github.com/vanderbilt-ai-studies/ai1010-final-project/issues/6) (17:11:42) and the reworded hint `3332750` (17:12:33), with before and after results.

## 8. Move the repository to the course organization (17:16:36)

> Yes, move it

**Led to:** `2f69b22` (17:17:31): repository moved to `vanderbilt-ai-studies`, links updated.
