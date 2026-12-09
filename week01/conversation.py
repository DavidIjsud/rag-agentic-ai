"""Exercise 2.2: watch a conversation grow (3 requests).

Book: Chapter 2, Exercise 2.2. Use the ask() pattern from section 2.6 to
have that section's three-turn conversation, and print the input tokens of
each call.

Then answer in the Findings comment at the end of this file.

Check your code (no requests):  uv run --with pytest pytest week01/test_ex2_2_conversation.py
Run the exercise (3 requests):  uv run week01/conversation.py
"""

from langchain_core.messages import HumanMessage, SystemMessage

from rag_agentic_ai.llm import get_model  # pyright: ignore[reportMissingImports]

SYSTEM = "Eres el asistente de una zapatería de La Paz."
TURNS = [
    "Hola, ¿tienen zapatillas para correr?",
    "Talla 40.",
    "Sí, porfa.",
]
MODEL = "google_genai:gemini-3.5-flash-lite"


def ask(model, history: list, text: str) -> tuple[str, int]:
    """Add the customer's text to history, send the whole history, keep the reply.

    Return the reply's text and the input tokens of this call. It's the
    ask() from section 2.6, with the model and the history passed in, so
    the tests can use a fake model.
    """
    # TODO: write this function. Section 2.6 shows the pattern.
    raise NotImplementedError


def main() -> None:
    model = get_model(MODEL)
    history = [SystemMessage(SYSTEM)]
    # TODO: ask each turn in TURNS, printing the customer's text, the reply
    # and the input tokens of each call.
    # TODO: print the total input tokens across the three calls.


if __name__ == "__main__":
    main()


# Findings (write your answers here after you run it):
# - Do the input tokens grow the way Figure 2.5 shows?
# - The total input across the three calls, compared with the tokens the
#   customer typed (estimate those with the four-characters rule):
