# CLAUDE.md

Instructions for the coding agent working in this repo.

## Project

Orgo Mechanism Checker: checks a student's organic chemistry mechanism step by step and explains the **first** wrong step. Read `SPEC.md` first. It is the source of truth. `README.md` explains the ambition and key decisions.

## Working rules

1. **Build from SPEC.md.** If you want to change behavior, propose the change by editing SPEC.md and adding a Change log row linking the issue or result that caused it.
2. **Evidence must be real and made at the time.** Never write a result you did not actually run. Each file in `results/` must name its inputs, the commit it ran against, and the raw output.
3. **Do not mark something as passing unless a check ran.** If a run is blocked (missing tool, API error), record it as **blocked**, never as a pass. Do not describe untested behavior as working.
4. **Failures are worth keeping.** When a test case fails, record what was tried, what happened, and what we learned in a GitHub issue. Do not delete or hide failing cases.
5. **Deterministic checks first.** Atom, charge, and valence checks should be code (e.g., RDKit) rather than an LLM judgment. Use the LLM only for the reasoned checks.
6. **Stop at the first failing step** and do not reveal the full correct mechanism unless asked (AC4, AC9).
7. **Small commits with clear messages.** Commit after each meaningful step so the history shows the work.
8. **Tests live in `tests/`** using the case template in SPEC.md. Record each case's source.

## Conventions

- Language and tooling: not chosen yet. The agent picks a stack when it sets up the project (Python with RDKit is a reasonable fit for the deterministic checks). Record the choice here and in a GitHub issue with the reason.
- Run tests with: _fill in once the stack is chosen._
- Keep secrets (API keys) out of the repo. Use environment variables and `.gitignore`.

## Disclosure

AI use in this project is encouraged and must be disclosed in `README.md` (what the AI did, what I decided and verified). Credit data and sources used in `tests/`.
