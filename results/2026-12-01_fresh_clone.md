# Result: fresh-clone run (criterion E9, issue #5)

- **Input:** the README "How to run" commands, run on a new clone of https://github.com/raphaelreins07-hash/ai1010-final-project
- **Commit:** `9d8bef4063c576b72d99a531fed386a6b962fed2` (the commit the clone checked out)
- **Run at:** 2026-12-01, macOS, system `python3` (3.9.6)
- **Environment:** started with `env -i` so only `HOME` and `PATH` were set: no API key and no other environment variables
- **Standard (SPEC E9):** $0 per check; runs from a fresh clone with the README commands, no keys or environment variables
- **Result:** meets the standard. All 18 cases ran (14 MATCH, 4 NOT CAUGHT, exit code 0), no files were written, and no network was used after `pip install`.

## Raw output

```text
$ env   # whole environment for this run
HOME PATH PWD SHLVL _ 
$ git clone https://github.com/raphaelreins07-hash/ai1010-final-project.git
(cloned commit: 9d8bef4063c576b72d99a531fed386a6b962fed2)
$ python3 -m venv .venv
$ .venv/bin/pip install -r requirements.txt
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
 T17  expected: unsure                                 got: pass                                   NOT CAUGHT
 T18  expected: unsure                                 got: unsure                                 MATCH
(exit code 0)
$ git status --short | wc -l   # files written by the run
       0
```
