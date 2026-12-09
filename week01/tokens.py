"""Exercise 2.1: count tokens in two languages (2 requests).

Book: Chapter 2, Exercise 2.1. Send the same question in Spanish and in
English, each with the system message "Reply only: OK" so the answers stay
tiny. For each language, print the number of characters, the input tokens
and the characters per token.

Then answer in the Findings comment at the end of this file.

Check your code (no requests):  uv run --with pytest pytest week01/test_ex2_1_tokens.py
Run the exercise (2 requests):  uv run week01/tokens.py
"""

from langchain_core.messages import HumanMessage, SystemMessage

from rag_agentic_ai.llm import get_model  # pyright: ignore[reportMissingImports]

SYSTEM = "Reply only: OK"
QUESTIONS = {
    "Spanish": "¿Qué zapatillas me recomiendas para caminar todo el día?",
    "English": "Which sneakers do you recommend for walking all day?",
}
MODEL = "google_genai:gemini-3.5-flash-lite"  # the chapter: Flash-Lite where you can


def chars_per_token(characters: int, tokens: int) -> float:
    """Return characters per token, rounded to 2 decimals.

    Raise ValueError if tokens is 0 or less.
    """
    # TODO: write this function.
    raise NotImplementedError


def count_input_tokens(model, question: str) -> int:
    """Send SYSTEM and the question to the model, and return its input tokens.

    The model comes in as a parameter, so the tests can pass a fake model
    and spend no requests.
    """
    # TODO: build the two messages, call the model, and read the input
    # tokens from the reply's usage_metadata.
    raise NotImplementedError


def main() -> None:
    model = get_model(MODEL)
    # TODO: for each language, print the characters, the input tokens and
    # the characters per token. (The input tokens include the system
    # message, so the characters per token come out a little low.)
    # TODO: the system message adds the same tokens to both calls, so also
    # print the difference in input tokens between the two languages.


if __name__ == "__main__":
    main()


# Findings (write your answers here after you run it):
# - Which language needed more tokens?
# - How does that compare with the rule of four characters per token?
