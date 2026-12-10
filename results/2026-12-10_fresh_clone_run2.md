# Result: fresh-clone run after the #7 change (criterion E9)

- **Input:** the README "How to run" commands, run on a new clone of https://github.com/vanderbilt-ai-studies/ai1010-final-project
- **Commit:** `ada7dd0c0187879b399ce17e87dc5318c9eb4463` (the commit the clone checked out; it includes the no-charge screen, 077bd17)
- **Run at:** 2026-12-10, macOS, system `python3` (3.9.6)
- **Environment:** started with `env -i`, so only `HOME` and `PATH` were set: no API key and no other environment variables
- **Standard (SPEC E9):** $0 per check; runs from a fresh clone with the README commands, with no keys or environment variables
- **Result:** meets the standard. All 19 cases ran (16 MATCH, 3 NOT CAUGHT, exit code 0), and the run wrote no files.

## Raw output

```text
$ env   # whole environment for this run
PATH PWD SHLVL HOME _ 
$ git clone https://github.com/vanderbilt-ai-studies/ai1010-final-project.git
(cloned commit: ada7dd0c0187879b399ce17e87dc5318c9eb4463)
$ python3 -m venv .venv
$ .venv/bin/pip install -r requirements.txt
(pip exit code 0)
$ .venv/bin/python scripts/run_all.py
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
(exit code 0)
$ git status --short | wc -l   # files written by the run
       0
```
