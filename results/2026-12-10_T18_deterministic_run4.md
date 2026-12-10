# Result: T18, rule-based checks

- **Input case:** `tests/cases/T18.yaml` (Radical chain bromination of methane (out of scope))
- **Commit:** `7ea36c2b4d1b4c0cbdeceb409a7ad73ca1330e8f`
- **Run at:** 2026-12-10T17:18:04-06:00
- **Command:** `python -m orgo_checker tests/cases/T18.yaml`
- **Exit code:** 0
- **Expected:** verdict = `unsure`, first failing step = `none`, rule = `none`
- **Actual:** verdict = `unsure`, first failing step = `none`, rule = `none`
- **Result:** MATCH

Checks: scope screen, then atom balance, charge balance, valence, unexpected radicals (all code, no AI).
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
notes: "Radical mechanisms are not in SPEC.md's chemistry coverage. The steps are a correct initiation and two propagation steps. This case first exposed a conflict: the radical rule (issue #2) flagged it as an error before anything could say unsure. Resolved in issue #3 by running a scope screen first; the light (hv) condition now gives unsure."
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
