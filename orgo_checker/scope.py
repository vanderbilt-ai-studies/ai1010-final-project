"""Scope check (code), run before any step is checked. See SPEC.md, Intended behavior 2.

The checker covers ionic (polar) mechanisms only. If the conditions or the
student's arrow descriptions name a radical or pericyclic mechanism, the right
answer is "unsure (out of scope)", not a verdict on the steps. Without this
check, the deterministic radical rule would call a correct radical mechanism
wrong (issue #3, test case T18).

This is a keyword screen. It only catches mechanisms described in these words;
anything it misses goes on to the per-step checks.
"""
import re

SIGNALS = {
    "radical": [
        r"light", r"h\s?v", r"hν", r"uv", r"peroxides?", r"roor", r"aibn",
        r"homoly\w*", r"radicals?",
    ],
    "pericyclic": [
        r"cycloadditions?", r"diels[\s-]alder", r"pericyclic", r"electrocyclic",
        r"sigmatropic", r"\[\s*[24]\s*\+\s*[24]\s*\]",
    ],
}
_PATTERNS = {
    kind: re.compile(r"(?<![\w\[])(?:" + "|".join(words) + r")(?![\w\]])", re.IGNORECASE)
    for kind, words in SIGNALS.items()
}


def screen(student):
    """Return None if nothing out of scope was found, else {"kind": ..., "matches": [...]}.

    Looks only at the student's conditions and arrow descriptions.
    """
    texts = [student.get("conditions") or ""] + [s.get("arrows") or "" for s in student["steps"]]
    joined = " | ".join(texts)
    for kind, pattern in _PATTERNS.items():
        found = sorted({m.group(0).strip().lower() for m in pattern.finditer(joined)})
        if found:
            return {"kind": kind, "matches": found}
    return None


def out_of_scope_message(hit):
    words = ", ".join(f"'{w}'" for w in hit["matches"])
    return (
        f"Unsure: this looks like a {hit['kind']} mechanism (your conditions or arrows mention {words}). "
        "The checker only covers ionic mechanisms (SN1, SN2, E1, E2, acid/base proton transfer, "
        "carbonyl addition, electrophilic addition to alkenes), so it did not check any steps."
    )
