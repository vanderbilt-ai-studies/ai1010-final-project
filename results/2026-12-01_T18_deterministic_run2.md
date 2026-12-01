# Result: T18, deterministic checks

- **Input case:** `tests/cases/T18.yaml` (Radical chain bromination of methane (out of scope))
- **Commit:** `ee4483b08425001fda4dc8416124924c94c2558a`
- **Run at:** 2026-12-01T16:41:09-06:00
- **Command:** `python -m orgo_checker --checks deterministic tests/cases/T18.yaml`
- **Exit code:** 0
- **Expected:** verdict = `unsure`, first failing step = `none`, rule = `none`
- **Actual:** verdict = `unsure`, first failing step = `none`, rule = `none`
- **Result:** MATCH

Only the deterministic checks ran. The reasoned (arrow-pushing) check was not included in this run.
The case's source is `unconfirmed` (None. Written by Claude Code (AI) as a deliberate test case; not taken from the textbook.).

## Raw output

```json
{
  "verdict": "unsure",
  "first_failing_step": null,
  "rule_broken": null,
  "message": "Unsure: this looks like a radical mechanism (your conditions or arrows mention 'homolytically', 'hv', 'light', 'radical'). The checker only covers ionic mechanisms (SN1, SN2, E1, E2, acid/base proton transfer, carbonyl addition, electrophilic addition to alkenes), so it did not check any steps.",
  "steps_checked": [],
  "checks_run": [
    "scope"
  ],
  "scope": {
    "status": "out_of_scope",
    "kind": "radical",
    "matches": [
      "homolytically",
      "hv",
      "light",
      "radical"
    ]
  }
}
```

## Input case file (as run)

```yaml
id: T18
name: "Radical chain bromination of methane (out of scope)"
acceptance_criteria: [AC8]
mechanism_type: out_of_scope
source:
  citation: "None. Written by Claude Code (AI) as a deliberate test case; not taken from the textbook."
  status: unconfirmed
notes: "Radical mechanisms are not in SPEC.md's chemistry coverage. The steps are a correct initiation and two propagation steps. Known conflict: the deterministic radical rule (issue #2) flags step 1 as an error before any scope check can say unsure."
starting_materials: ["C", "BrBr"]
conditions: "Br2, light (hv)"
initial_species: "C.BrBr.BrBr"
steps:
  - n: 1
    arrows: "light splits the Br-Br bond homolytically; one electron goes to each Br"
    species: "C.[Br].[Br].BrBr"
  - n: 2
    arrows: "a Br radical takes an H atom from methane"
    species: "[CH3].Br.[Br].BrBr"
  - n: 3
    arrows: "the methyl radical takes a Br atom from Br2"
    species: "CBr.Br.[Br].[Br]"
expected:
  verdict: unsure
  first_failing_step: "none"
  rule_broken: none
  explanation: "Out of scope (radical chain). The tool should say it cannot verify this mechanism type, not call the radical an error."
reference_mechanism: "Initiation (Br2 -> 2 Br.), propagation (Br. + CH4 -> HBr + CH3.; CH3. + Br2 -> CH3Br + Br.)."
```
