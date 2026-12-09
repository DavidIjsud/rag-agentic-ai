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

from langchain_core.tracers.langchain import wait_for_all_tracers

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
    if tokens <= 0:
        raise ValueError("tokens must be greater than 0")
    return round(characters / tokens, 2)


def count_input_tokens(model, question: str) -> int:
    """Send SYSTEM and the question to the model, and return its input tokens.

    The model comes in as a parameter, so the tests can pass a fake model
    and spend no requests.
    """
    # TODO: build the two messages, call the model, and read the input
    # tokens from the reply's usage_metadata.
    response = model.invoke([SystemMessage(SYSTEM), HumanMessage(question)])
    return response.usage_metadata.get("input_tokens", 0)


def main() -> None:
    model = get_model(MODEL)
    tokens_by_language = {}
    for language, question in QUESTIONS.items():
        characters = len(question)
        tokens = count_input_tokens(model, question)
        tokens_by_language[language] = tokens
        ratio = chars_per_token(characters, tokens)
        print(f"{language:<8} {characters:>5} {tokens:>6} {ratio:>11.2f}")

    difference = tokens_by_language["Spanish"] - tokens_by_language["English"]
    print(f"Difference (Spanish minus English): {difference} tokens")
    wait_for_all_tracers()  # wait for the traces to be sent to LangSmith

if __name__ == "__main__":
    main()


# Findings (write your answers here after you run it):
# - Which language needed more tokens?
# - How does that compare with the rule of four characters per token?
