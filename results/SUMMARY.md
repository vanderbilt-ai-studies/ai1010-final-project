# Results summary: rule-based checker, T1 to T18

- **Commit:** `dbfd6c1ea90f1781aa7d6e94ec5e33e6b968546e` (every row below ran against this commit)
- **Run at:** 2026-12-01T16:57:29-06:00
- **Command:** `python scripts/run_all.py --record` (runs `python -m orgo_checker <case>` for each case)
- **Checks:** scope screen, then atom balance, charge balance, valence, unexpected radicals. All code; no AI or API.
- **Totals:** MATCH: 14, NOT CAUGHT: 4 (of 18)

MATCH = the checker returned the expected result. NOT CAUGHT = the expected result needs chemical reasoning that this version does not do (AC6/AC7 not built, AC8 partly covered). MISMATCH = the checker returned something else. BLOCKED = the check could not run. Earlier result files (including the BLOCKED runs of the removed AI check) are kept in this folder.

| Case | What it tests | Source | Expected | Rule-based checker returned | Result | Result file |
|---|---|---|---|---|---|---|
| T1 | AC1: SN2 of bromomethane with hydroxide; product has an extra CH2 | unconfirmed | fail at step 1 (atom_balance) | fail at step 1 (atom_balance) | MATCH | [2026-12-01_T1_deterministic_run3.md](2026-12-01_T1_deterministic_run3.md) |
| T2 | AC1: SN1 hydrolysis of tert-butyl bromide; atom error appears at step 2 | unconfirmed | fail at step 2 (atom_balance) | fail at step 2 (atom_balance) | MATCH | [2026-12-01_T2_deterministic_run3.md](2026-12-01_T2_deterministic_run3.md) |
| T3 | AC2: SN1 methanolysis of tert-butyl bromide; bromide drawn without its negative charge | unconfirmed | fail at step 1 (charge_balance) | fail at step 1 (charge_balance) | MATCH | [2026-12-01_T3_deterministic_run3.md](2026-12-01_T3_deterministic_run3.md) |
| T4 | AC3: SN2 of bromomethane with hydroxide; transition state drawn as a five-bond carbon intermediate | unconfirmed | fail at step 1 (valence) | fail at step 1 (valence) | MATCH | [2026-12-01_T4_deterministic_run3.md](2026-12-01_T4_deterministic_run3.md) |
| T5 | AC4: E1 dehydration of tert-butanol; charge errors at step 2 and step 3, report only step 2 | unconfirmed | fail at step 2 (charge_balance) | fail at step 2 (charge_balance) | MATCH | [2026-12-01_T5_deterministic_run3.md](2026-12-01_T5_deterministic_run3.md) |
| T6 | AC5: SN2 twice: dioxane displaces methyl sulfate, then water displaces dioxane, giving 2-octanol | confirmed | pass | pass | MATCH | [2026-12-01_T6_deterministic_run3.md](2026-12-01_T6_deterministic_run3.md) |
| T7 | AC5: SN1 hydrolysis of tert-butyl cyclopropyl ether | confirmed | pass | pass | MATCH | [2026-12-01_T7_deterministic_run3.md](2026-12-01_T7_deterministic_run3.md) |
| T8 | AC5: SN2-type attack by a cyclopropyl carbanion on a tert-butyl peroxy ester | confirmed | pass | pass | MATCH | [2026-12-01_T8_deterministic_run3.md](2026-12-01_T8_deterministic_run3.md) |
| T9 | AC5: Electrophilic addition of HBr to 3-bromocyclopentene via a bromonium ion | confirmed | pass | pass | MATCH | [2026-12-01_T9_deterministic_run3.md](2026-12-01_T9_deterministic_run3.md) |
| T10 | AC5: E2 of tert-butyl bromide with hydroxide (concerted, one step) | confirmed | pass | pass | MATCH | [2026-12-01_T10_deterministic_run3.md](2026-12-01_T10_deterministic_run3.md) |
| T11 | AC5: E1 of 2-bromo-2,3-dimethylpentane in water | confirmed | pass | pass | MATCH | [2026-12-01_T11_deterministic_run3.md](2026-12-01_T11_deterministic_run3.md) |
| T12 | AC5: SN1 of 2-bromo-2,3-dimethylpentane in water with a correct hydride shift | confirmed | pass | pass | MATCH | [2026-12-01_T12_deterministic_run3.md](2026-12-01_T12_deterministic_run3.md) |
| T13 | AC6: SN1 of 2-bromo-3-methylbutane in water; student skips the hydride shift to the tertiary cation | unconfirmed | fail at step 2 (missed_rearrangement) | pass | NOT CAUGHT | [2026-12-01_T13_deterministic_run3.md](2026-12-01_T13_deterministic_run3.md) |
| T14 | AC5, AC6: SN1 of 2-bromo-3-methylbutane in water with the correct hydride shift (control for T13) | unconfirmed | pass | pass | MATCH | [2026-12-01_T14_deterministic_run3.md](2026-12-01_T14_deterministic_run3.md) |
| T15 | AC7: Acetic acid + hydroxide; student has hydroxide give up its proton to acetic acid (acid/base roles reversed) | unconfirmed | fail at step 1 (reversed_roles) | pass | NOT CAUGHT | [2026-12-01_T15_deterministic_run3.md](2026-12-01_T15_deterministic_run3.md) |
| T16 | AC7: SN2 of bromomethane with methoxide; arrow drawn from the electrophile to the nucleophile | unconfirmed | fail at step 1 (reversed_roles) | pass | NOT CAUGHT | [2026-12-01_T16_deterministic_run3.md](2026-12-01_T16_deterministic_run3.md) |
| T17 | AC8: Diels-Alder of butadiene and ethylene (out of scope) | unconfirmed | unsure | pass | NOT CAUGHT | [2026-12-01_T17_deterministic_run3.md](2026-12-01_T17_deterministic_run3.md) |
| T18 | AC8: Radical chain bromination of methane (out of scope) | unconfirmed | unsure | unsure | MATCH | [2026-12-01_T18_deterministic_run3.md](2026-12-01_T18_deterministic_run3.md) |
