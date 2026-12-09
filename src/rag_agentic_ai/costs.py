"""Paid-tier prices, so you can see what a call would on a paid plan."""


# USD per 1M tokens: (input, output), Standard paid tier, from
# ai.google.dev/gemini-api/docs/pricing, checked 8 Dec 2026.
PRICES: dict[ str, tuple[ float, float ]  ] = {
     "gemini-3.5-flash" : ( 1.50, 9.00 ),
     "gemini-3.5-flash-lite" : ( 0.30, 2.50 ),
}

DAYS_PER_MONTH = 30

def cost_usd( input_tokens: int, output_tokens: int, price_in:float , price_out:float ) -> float:
    """Return the cost in USD for a call with the given number of input and output tokens."""
    return input_tokens / 1_000_000 * price_in + output_tokens / 1_000_000 * price_out


def cost_per_month(
    conversations_per_day: int,
    calls_per_conversation: int,
    input_tokens: int,
    output_tokens: int,
    price_in: float,
    price_out: float,
) -> float:
    """Return the cost in USD of a month (DAYS_PER_MONTH days) of calls.

    input_tokens and output_tokens are per call. Prices are in USD per
    million tokens, like the values in PRICES.
    """
    calls_per_month = DAYS_PER_MONTH * conversations_per_day * calls_per_conversation
    return calls_per_month * cost_usd(input_tokens, output_tokens, price_in, price_out)
