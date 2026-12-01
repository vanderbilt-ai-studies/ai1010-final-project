"""Tests for how scripts/run_case.py labels a result. No files are written."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import run_case  # noqa: E402


def test_labels():
    assert run_case.label(("fail", 1, "atom_balance"), ("fail", 1, "atom_balance")) == "MATCH"
    assert run_case.label(("fail", 2, "missed_rearrangement"), ("pass", "none", "none")) == "NOT CAUGHT"
    assert run_case.label(("unsure", "none", "none"), ("pass", "none", "none")) == "NOT CAUGHT"
    # A wrong deterministic verdict is a real mismatch, never "not caught".
    assert run_case.label(("fail", 1, "atom_balance"), ("pass", "none", "none")) == "MISMATCH"
    assert run_case.label(("pass", "none", "none"), ("fail", 1, "radical")) == "MISMATCH"


def test_reasoning_case_flagged_by_rules_is_mismatch():
    # If a rule-based check fired on a case that expects a reasoning error, that is a mismatch to investigate.
    assert run_case.label(("fail", 2, "reversed_roles"), ("fail", 1, "charge_balance")) == "MISMATCH"
