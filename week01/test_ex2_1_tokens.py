"""Tests for Exercise 2.1. They use a fake model, so they spend no requests.

Run: uv run --with pytest pytest week01/test_ex2_1_tokens.py
"""

import pytest
from langchain_core.messages import HumanMessage, SystemMessage

from tokens import SYSTEM, chars_per_token, count_input_tokens  # pyright: ignore[reportMissingImports]


class FakeReply:
    """Looks like a model's reply. Only usage_metadata matters here."""

    def __init__(self, input_tokens: int):
        self.usage_metadata = {
            "input_tokens": input_tokens,
            "output_tokens": 1,
            "total_tokens": input_tokens + 1,
        }


class FakeModel:
    """Records the messages it receives and reports a fixed number of input tokens."""

    def __init__(self, input_tokens: int):
        self.input_tokens = input_tokens
        self.received = []

    def invoke(self, messages):
        self.received.append(messages)
        return FakeReply(self.input_tokens)


def test_chars_per_token_matches_week_0():
    # Week 0: 125 characters became 33 input tokens.
    assert chars_per_token(125, 33) == pytest.approx(3.79)


def test_chars_per_token_rejects_zero_tokens():
    with pytest.raises(ValueError):
        chars_per_token(10, 0)


def test_count_input_tokens_reads_usage_metadata():
    model = FakeModel(input_tokens=17)
    assert count_input_tokens(model, "Hola") == 17


def test_count_input_tokens_sends_system_then_question():
    model = FakeModel(input_tokens=17)
    count_input_tokens(model, "Hola")
    assert len(model.received) == 1, "exactly one call"
    system, question = model.received[0]
    assert isinstance(system, SystemMessage) and system.content == SYSTEM
    assert isinstance(question, HumanMessage) and question.content == "Hola"
