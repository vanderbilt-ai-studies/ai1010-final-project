# Result: fresh-clone run with 22 cases (criterion E9)

- **Input:** the README "How to run" commands, run on a new clone of https://github.com/vanderbilt-ai-studies/ai1010-final-project
- **Commit:** `bedc9050a60475a0430e7df5399df7e33a3fda80` (the commit the clone checked out)
- **Run at:** 2026-12-10, macOS, system `python3` (3.9.6)
- **Environment:** started with `env -i`, so only `HOME` and `PATH` were set: no API key and no other environment variables
- **Standard (SPEC E9):** $0 per check; runs from a fresh clone with the README commands, with no keys or environment variables
- **Result:** meets the standard. All 22 cases ran (19 MATCH, 3 NOT CAUGHT, exit code 0), and the run wrote no files.

## Raw output

```text
commit: bedc9050a60475a0430e7df5399df7e33a3fda80
WARNING: You are using pip version 21.2.4; however, version 26.0.1 is available.
You should consider upgrading via the '/private/tmp/claude-501/s/374673459706/scratchpad/fresh3/ai1010-final-project/.venv/bin/python3 -m pip install --upgrade pip' command.
  T1  expected: fail at step 1 (atom_balance)          got: fail at step 1 (atom_balance)          MATCH
  T2  expected: fail at step 2 (atom_balance)          got: fail at step 2 (atom_balance)          MATCH
  T3  expected: fail at step 1 (charge_balance)        got: fail at step 1 (charge_balance)        MATCH
  T4  expected: fail at step 1 (valence)               got: fail at step 1 (valence)               MATCH
  T5  expected: fail at step 2 (charge_balance)        got: fail at step 2 (charge_balance)        MATCH
  T6  expected: pass                                   got: pass                                   MATCH
  T7  expected: pass                                   got: pass                                   MATCH
  T8  expected: pass                                   got: pass                                   MATCH
  T9  expected: pass                                   got: pass                                   MATCH
 T10  expected: pass                                   got: pass                                   MATCH
 T11  expected: pass                                   got: pass                                   MATCH
 T12  expected: pass                                   got: pass                                   MATCH
 T13  expected: fail at step 2 (missed_rearrangement)  got: pass                                   NOT CAUGHT
 T14  expected: pass                                   got: pass                                   MATCH
 T15  expected: fail at step 1 (reversed_roles)        got: pass                                   NOT CAUGHT
 T16  expected: fail at step 1 (reversed_roles)        got: pass                                   NOT CAUGHT
 T17  expected: unsure                                 got: unsure                                 MATCH
 T18  expected: unsure                                 got: unsure                                 MATCH
 T19  expected: unsure                                 got: unsure                                 MATCH
 T20  expected: fail at step 1 (charge_balance)        got: fail at step 1 (charge_balance)        MATCH
 T21  expected: fail at step 1 (valence)               got: fail at step 1 (valence)               MATCH
 T22  expected: fail at step 3 (atom_balance)          got: fail at step 3 (atom_balance)          MATCH
exit code: 0
files changed after run: 0
```
