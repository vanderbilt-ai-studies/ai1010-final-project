"""Tests for the reasoned check and the full pipeline that make NO API calls.

A fake client stands in for the Anthropic API, so these check the plumbing
(blocked without a key, verdict mapping, stop rules, what the model is sent),
not the chemistry judgement. The chemistry judgement is only shown by real
runs recorded in results/.
"""
import json
from types import SimpleNamespace

import yaml

from orgo_checker import reasoned
from orgo_checker.__main__ import student_input
from orgo_checker.pipeline import check_full

T13 = yaml.safe_load(open("tests/cases/T13.yaml"))


class FakeClient:
    def __init__(self, payload, stop_reason="end_turn"):
        self.calls = []
        self.payload, self.stop_reason = payload, stop_reason
        self.beta = SimpleNamespace(messages=SimpleNamespace(create=self._create))

    def _create(self, **kwargs):
        self.calls.append(kwargs)
        block = SimpleNamespace(type="text", text=json.dumps(self.payload))
        return SimpleNamespace(stop_reason=self.stop_reason, content=[block])


def test_blocked_without_api_key(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    r = reasoned.check_step(student_input(T13), 0)
    assert r["status"] == "blocked" and "ANTHROPIC_API_KEY" in r["message"]


def test_student_input_excludes_answers():
    inp = student_input(T13)
    text = json.dumps(inp)
    assert "expected" not in inp and "reference_mechanism" not in inp
    assert "hydride shift" not in text  # the reference mechanism's wording never reaches the model


def test_sdk_request_is_student_input_only():
    """Real SDK, fake HTTP transport: checks the exact request body sent, with no network and no real key."""
    import anthropic
    import httpx

    seen = {}

    def handler(req):
        seen["body"] = json.loads(req.content)
        seen["beta"] = req.headers.get("anthropic-beta")
        reply = {"verdict": "error", "rule": "missed_rearrangement", "hint": "Look at the cation.", "could_not_verify": ""}
        return httpx.Response(200, json={
            "id": "msg_test", "type": "message", "role": "assistant", "model": "claude-opus-5-5",
            "content": [{"type": "text", "text": json.dumps(reply)}],
            "stop_reason": "end_turn", "stop_sequence": None, "usage": {"input_tokens": 1, "output_tokens": 1}})

    client = anthropic.Anthropic(api_key="offline-test", http_client=httpx.Client(transport=httpx.MockTransport(handler)))
    r = reasoned.check_step(student_input(T13), 1, client=client)
    assert (r["status"], r["rule"]) == ("fail", "missed_rearrangement")

    body = seen["body"]
    assert body["model"] == "claude-opus-5-5" and body["fallbacks"] == "default"
    assert seen["beta"] == "server-side-fallback-2026-07-01"
    assert body["output_config"]["format"]["type"] == "json_schema"
    content = body["messages"][0]["content"]
    assert "Step 2:" in content and "Step 3:" not in content      # later steps are not sent
    assert "2-methyl-2-butanol" not in content                     # reference mechanism wording
    assert "missed_rearrangement" not in content                   # expected rule


def test_verdict_mapping():
    def run(payload, stop="end_turn"):
        return reasoned.check_step(student_input(T13), 0, client=FakeClient(payload, stop))
    assert run({"verdict": "ok", "rule": "none", "hint": "", "could_not_verify": ""})["status"] == "pass"
    r = run({"verdict": "error", "rule": "missed_rearrangement", "hint": "h", "could_not_verify": ""})
    assert (r["status"], r["rule"]) == ("fail", "missed_rearrangement")
    assert run({"verdict": "unsure", "rule": "out_of_scope", "hint": "", "could_not_verify": "x"})["status"] == "unsure"
    assert run({"verdict": "ok", "rule": "none", "hint": "", "could_not_verify": ""}, stop="refusal")["status"] == "unsure"


def test_pipeline_skips_reasoned_when_deterministic_fails():
    calls = []
    case = yaml.safe_load(open("tests/cases/T1.yaml"))
    r = check_full(student_input(case), reasoned_check=lambda s, i: calls.append(i))
    assert (r["verdict"], r["failed_check"], r["rule_broken"]) == ("fail", "deterministic", "atom_balance")
    assert calls == []


def test_pipeline_stops_at_first_reasoned_failure():
    calls = []

    def fake(student, i):
        calls.append(i)
        return {"status": "fail", "rule": "missed_rearrangement", "message": "m"} if i == 1 else \
               {"status": "pass", "rule": None, "message": ""}
    r = check_full(student_input(T13), reasoned_check=fake)
    assert (r["first_failing_step"], r["rule_broken"], r["failed_check"]) == (2, "missed_rearrangement", "reasoned")
    assert calls == [0, 1]  # step 3 never checked


def test_pipeline_blocked_is_not_a_pass(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    r = check_full(student_input(T13))
    assert r["verdict"] == "blocked" and r["first_failing_step"] is None
