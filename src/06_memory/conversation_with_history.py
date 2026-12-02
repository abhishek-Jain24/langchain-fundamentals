"""Conversation with history

RunnableWithMessageHistory loads saved messages before each question
and stores the new question and reply afterward.
InMemoryChatMessageHistory keeps that list in memory.

The list is not written to a database. It is lost when this program ends.
The ChatOpenAI call needs an API key and can cost a small amount.

Run from the project root:
    python src/06_memory/conversation_with_history.py

Example input:
    My name is Ava.
    What is my name?

Example output:
    The second answer can use the name from the first turn.
    Live wording varies.
"""

import os
import sys

from dotenv import load_dotenv
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableWithMessageHistory
from langchain_openai import ChatOpenAI


def main():
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    model_name = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    if not api_key or api_key == "your_openai_api_key_here":
        sys.exit("OPENAI_API_KEY is missing. Copy .env.example to .env and add your key.")

    model = ChatOpenAI(model=model_name, api_key=api_key, temperature=0)
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a patient tutor. Use the conversation history. Answer in one sentence."),
        MessagesPlaceholder("history"),
        ("human", "{question}"),
    ])
    chain = prompt | model | StrOutputParser()

    # The session id selects one history object from this dictionary.
    histories = {}

    def get_history(session_id):
        if session_id not in histories:
            histories[session_id] = InMemoryChatMessageHistory()
        return histories[session_id]

    # history_messages_key is the MessagesPlaceholder filled with saved messages.
    with_history = RunnableWithMessageHistory(
        chain,
        get_history,
        input_messages_key="question",
        history_messages_key="history",
    )
    config = {"configurable": {"session_id": "demo"}}

    print("Lesson: Conversation with history")
    first = with_history.invoke({"question": "My name is Ava."}, config=config)
    print("First answer:", first)
    second = with_history.invoke({"question": "What is my name?"}, config=config)
    print("Second answer:", second)

    saved = get_history("demo").messages
    print("Stored messages:", len(saved))
    for message in saved:
        print(message.type + ":", message.content)
    print("This history is cleared when the program exits.")


if __name__ == "__main__":
    main()
