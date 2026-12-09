"""Tests for Exercise 2.2. They use a fake model, so they spend no requests.

Run: uv run --with pytest pytest week01/test_ex2_2_conversation.py
"""

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

from conversation import ask  # pyright: ignore[reportMissingImports]


class FakeModel:
    """Replies "OK 1", "OK 2"... and reports 10 input tokens per message received."""

    def __init__(self):
        self.received = []  # what each call sent, copied at that moment
        self.replies = []

    def invoke(self, messages):
        self.received.append(list(messages))
        tokens = 10 * len(messages)
        reply = AIMessage(
            content=f"OK {len(self.received)}",
            usage_metadata={
                "input_tokens": tokens,
                "output_tokens": 2,
                "total_tokens": tokens + 2,
            },
        )
        self.replies.append(reply)
        return reply


def new_history():
    return [SystemMessage("Eres el asistente de una zapatería de La Paz.")]


def test_ask_returns_the_reply_text_and_input_tokens():
    model = FakeModel()
    text, tokens = ask(model, new_history(), "Hola")
    assert text == "OK 1"
    assert tokens == 20  # 2 messages sent: the system message and "Hola"


def test_each_call_sends_the_whole_history():
    model = FakeModel()
    history = new_history()
    for turn in ["uno", "dos", "tres"]:
        ask(model, history, turn)
    sizes = [len(sent) for sent in model.received]
    assert sizes == [2, 4, 6], "each call must carry every earlier message"


def test_history_keeps_questions_and_replies_in_order():
    model = FakeModel()
    history = new_history()
    ask(model, history, "uno")
    ask(model, history, "dos")
    assert [type(m) for m in history] == [
        SystemMessage, HumanMessage, AIMessage, HumanMessage, AIMessage,
    ]
    assert history[1].content == "uno"
    assert history[3].content == "dos"


def test_the_reply_itself_goes_into_the_history():
    model = FakeModel()
    history = new_history()
    ask(model, history, "uno")
    assert history[2] is model.replies[0], (
        "append the reply object itself, not a copy: it carries metadata, "
        "such as Gemini's thought signatures, that later calls may need"
    )
