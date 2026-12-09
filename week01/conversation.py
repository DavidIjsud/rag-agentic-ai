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

from langchain_core.tracers.langchain import wait_for_all_tracers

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
    history.append(HumanMessage(text))
    reply = model.invoke(history)
    history.append(reply)
    input_tokens = reply.usage_metadata.get("input_tokens", 0)
    return reply.content, input_tokens


def main() -> None:
    model = get_model(MODEL, timeout=90, max_retries=2) 
    history = [SystemMessage(SYSTEM)]
    total = 0
    # TODO: ask each turn in TURNS, printing the customer's text, the reply
    for number , text in enumerate(TURNS, start=1):
        reply, input_tokens = ask(model, history, text)
        total += input_tokens
        print(f"Call {number}: {input_tokens} input tokens")
        print(f"  Customer:  {text}")
        print(f"  Assistant: {input_tokens}")

    typed = sum(len(text) for text in TURNS) / 4  # the four-characters rule
    print(f"Total input across the {len(TURNS)} calls: {total} tokens")
    print(f"Tokens the customer typed: about {typed:.0f}")
    wait_for_all_tracers() 


if __name__ == "__main__":
    main()


# Findings (write your answers here after you run it):
# - Do the input tokens grow the way Figure 2.5 shows?
# - The total input across the three calls, compared with the tokens the
#   customer typed (estimate those with the four-characters rule):
