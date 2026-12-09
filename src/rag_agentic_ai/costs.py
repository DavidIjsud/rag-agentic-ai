"""Paid-tier prices, so you can see what a call would on a paid plan."""


PRICES: dict[ str, tuple[ float, float ]  ] = {
     "gemini-3.5-flash" : ( 1.50, 9.00 ),
     # TODO (Exercise 2.3): add "gemini-3.5-flash-lite": (input, output),
     # in USD per million tokens, from Google's pricing page.
}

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
    """Exercise 2.3: return the cost in USD of 30 days of calls.

    input_tokens and output_tokens are per call. Prices are in USD per
    million tokens, like the values in PRICES.
    """
    # TODO: write this function. Hint: cost_usd() already gives one call.
    raise NotImplementedError
