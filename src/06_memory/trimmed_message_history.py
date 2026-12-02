"""Trimmed message history

Sending every past message can make a prompt long.
trim_messages keeps only the most recent messages that fit a limit.
This lesson counts messages with len. It does not call a model.

The system message stays, because it holds the instructions.
Older turns drop off the front. The newest turns remain.

Run from the project root:
    python src/06_memory/trimmed_message_history.py

This lesson does not call a model, so it does not need an API key.
"""

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, trim_messages


def main():
    messages = [
        SystemMessage(content="You are a patient Python tutor."),
        HumanMessage(content="My name is Ava."),
        AIMessage(content="Hi Ava."),
        HumanMessage(content="I am learning loops."),
        AIMessage(content="A loop repeats a block of code."),
        HumanMessage(content="What should I practice next?"),
    ]

    # token_counter=len counts each message as 1. max_tokens=4 therefore
    # means four messages, not four language-model tokens.
    # strategy="last" keeps the newest messages.
    trimmed = trim_messages(
        messages,
        max_tokens=4,
        token_counter=len,
        strategy="last",
        start_on="human",
        include_system=True,
    )

    print("Lesson: Trimmed message history")
    print("Original messages:", len(messages))
    for message in messages:
        print(" ", message.type + ":", message.content)
    print("Trimmed messages:", len(trimmed))
    for message in trimmed:
        print(" ", message.type + ":", message.content)
    print("Trimming limits how much history is sent to the model.")
    print("This demo counts messages, not real tokens, because token_counter is len.")


if __name__ == "__main__":
    main()
