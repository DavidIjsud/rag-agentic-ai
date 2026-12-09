"""Tests for Exercise 2.3. No requests: they only do arithmetic.

Run: uv run --with pytest pytest tests/test_costs.py
"""

import pytest

from rag_agentic_ai.costs import PRICES, cost_per_month  # pyright: ignore[reportMissingImports]

FLASH_IN, FLASH_OUT = 1.50, 9.00  # Gemini 3.5 Flash, section 2.9


def test_no_thinking_row_of_section_2_9():
    # 100 conversations a day, 4 calls each, 1,500 input and 300 output tokens per call
    assert cost_per_month(100, 4, 1_500, 300, FLASH_IN, FLASH_OUT) == pytest.approx(59.40)


def test_thinking_row_of_section_2_9():
    # the same, plus 600 thinking tokens per call: 900 output tokens
    assert cost_per_month(100, 4, 1_500, 900, FLASH_IN, FLASH_OUT) == pytest.approx(124.20)


def test_flash_lite_prices_were_added():
    assert "gemini-3.5-flash-lite" in PRICES, "look up Flash-Lite's prices and add them"
    price_in, price_out = PRICES["gemini-3.5-flash-lite"]
    assert 0 < price_in < price_out, "(input, output), and output costs more than input"


def test_flash_lite_is_cheaper_than_flash():
    lite_in, lite_out = PRICES["gemini-3.5-flash-lite"]
    flash_in, flash_out = PRICES["gemini-3.5-flash"]
    assert lite_in < flash_in and lite_out < flash_out
