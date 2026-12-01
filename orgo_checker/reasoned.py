"""Reasoned (AI) check of one mechanism step, per SPEC.md.

Runs only on a step that already passed every deterministic check. Asks Claude
whether the arrow pushing makes chemical sense for the given conditions.

Rules this module follows:
- The API key is read only from the ANTHROPIC_API_KEY environment variable and
  is never printed or logged. No key, or a failed API call -> "blocked", never "pass".
- It receives only the student's input (starting materials, conditions, initial
  species, steps). It never sees the expected answer or a reference mechanism.
- Its hint must not give away the full correct mechanism or the product (AC9).
- If it cannot verify a step, or the reaction type is out of scope, it answers "unsure" (AC8).
"""
import json
import os

MODEL = "claude-opus-5-5"
FALLBACK_BETA = "server-side-fallback-2026-07-01"

IN_SCOPE = [
    "SN1", "SN2", "E1", "E2", "acid/base proton transfer",
    "carbonyl addition", "electrophilic addition to alkenes",
]
RULES = [
    "missed_rearrangement",    # a carbocation should rearrange (hydride/alkyl shift) to a more stable one first
    "reversed_roles",          # nucleophile/electrophile or acid/base roles swapped; arrow starts at the wrong species
    "poor_leaving_group",      # a group leaves that is too poor a leaving group under these conditions
    "unstable_intermediate",   # an intermediate that would not form under these conditions
    "wrong_proton_transfer",   # proton taken from/given to the wrong site, or by the wrong species
    "wrong_site",              # attack at the wrong atom
    "other",
]

SCHEMA = {
    "type": "object",
    "properties": {
        "verdict": {"type": "string", "enum": ["ok", "error", "unsure"]},
        "rule": {"type": "string", "enum": ["none", "out_of_scope"] + RULES},
        "hint": {"type": "string"},
        "could_not_verify": {"type": "string"},
    },
    "required": ["verdict", "rule", "hint", "could_not_verify"],
    "additionalProperties": False,
}

SYSTEM = f"""You check one step of a first-year organic chemistry student's arrow-pushing mechanism.

In scope: {", ".join(IN_SCOPE)}. Anything else (for example radical, pericyclic, or organometallic mechanisms) is out of scope: answer verdict "unsure" with rule "out_of_scope".

Code has already confirmed that this step conserves atoms and charge and has no impossible valences. Judge only whether the step makes chemical sense for the stated conditions: nucleophile/electrophile and acid/base roles, leaving group quality, carbocation stability and rearrangements, and proton transfer logic. The earlier steps have already passed; judge only the step you are asked about. Stereochemistry, kinetics, and yields are not checked.

Rules you may report when verdict is "error":
- missed_rearrangement: a carbocation should rearrange (1,2-hydride or alkyl shift) to a clearly more stable carbocation before the next step, and the student skipped it. A shift between carbocations of the same type (e.g. tertiary to tertiary) is not required.
- reversed_roles: the roles are swapped (the electrophile acts as the nucleophile, the acid acts as the base, or an arrow starts at the wrong species).
- poor_leaving_group, unstable_intermediate, wrong_proton_transfer, wrong_site, other.

Answer:
- verdict "ok" with rule "none" if the step is a sensible step under these conditions.
- verdict "error" with the single best-fitting rule if it is not.
- verdict "unsure" if you cannot verify the step with confidence or the reaction is out of scope. Say what you could not verify in could_not_verify. Do not guess.

The hint is shown to the student. Keep it to one or two sentences pointing at the rule they broke. Never give the full correct mechanism, the correct product, or the corrected step. Use an empty string for could_not_verify unless the verdict is "unsure"."""


def build_prompt(student, step_index):
    """student: dict with starting_materials, conditions, initial_species, steps (student input only)."""
    steps = student["steps"]
    lines = [
        f"Starting materials (SMILES): {', '.join(student['starting_materials']) or '(not given)'}",
        f"Conditions: {student['conditions'] or '(not given)'}",
        f"Everything present at the start (SMILES): {student['initial_species']}",
        "",
        "Student's steps so far:",
    ]
    for s in steps[: step_index + 1]:
        lines.append(f"Step {s['n']}: arrows: {s['arrows']} | everything present after the step (SMILES): {s['species']}")
    lines += ["", f"Check step {steps[step_index]['n']} only."]
    return "\n".join(lines)


def _blocked(reason):
    return {"status": "blocked", "rule": None, "message": reason}


def check_step(student, step_index, client=None):
    """Return {"status": pass|fail|unsure|blocked, "rule": str|None, "message": str}."""
    if client is None:
        key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
        if not key:
            return _blocked("ANTHROPIC_API_KEY is not set, so the reasoned check could not run.")
        import anthropic  # imported here so the deterministic checker works without the SDK
        client = anthropic.Anthropic(api_key=key)

    import anthropic

    try:
        response = client.beta.messages.create(
            model=MODEL,
            max_tokens=16000,
            betas=[FALLBACK_BETA],
            fallbacks="default",
            system=SYSTEM,
            output_config={"effort": "high", "format": {"type": "json_schema", "schema": SCHEMA}},
            messages=[{"role": "user", "content": build_prompt(student, step_index)}],
        )
    except anthropic.AuthenticationError:
        return _blocked("The API rejected the key in ANTHROPIC_API_KEY (authentication error).")
    except anthropic.PermissionDeniedError:
        return _blocked("The API key does not have permission to use this model.")
    except anthropic.RateLimitError:
        return _blocked("Rate limited by the API; try again later.")
    except anthropic.APIStatusError as e:
        return _blocked(f"API error (HTTP {e.status_code}).")
    except anthropic.APIConnectionError:
        return _blocked("Could not reach the API (network error).")

    if response.stop_reason == "refusal":
        return {"status": "unsure", "rule": None,
                "message": "The model declined to assess this step, so it could not be verified."}
    if response.stop_reason == "max_tokens":
        return {"status": "unsure", "rule": None,
                "message": "The model's answer was cut off, so this step could not be verified."}

    text = next((b.text for b in response.content if b.type == "text"), None)
    try:
        data = json.loads(text)
        verdict, rule = data["verdict"], data["rule"]
    except (TypeError, ValueError, KeyError):
        return {"status": "unsure", "rule": None,
                "message": "The model's answer could not be read, so this step could not be verified."}

    hint = (data.get("hint") or "").strip()
    if verdict == "ok":
        return {"status": "pass", "rule": None, "message": hint}
    if verdict == "error" and rule in RULES:
        return {"status": "fail", "rule": rule, "message": hint}
    why = (data.get("could_not_verify") or "").strip()
    if rule == "out_of_scope":
        why = "This reaction type is outside what the checker covers. " + why
    return {"status": "unsure", "rule": None, "message": (why or hint or "This step could not be verified.").strip()}
