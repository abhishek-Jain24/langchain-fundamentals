"""Conversation without history

Each model call knows only the messages you send in that call.
A second call does not remember the first one.
To remember, the program must send the earlier messages again.

Run from the project root:
    python src/06_memory/conversation_without_history.py

Example input:
    Call 1: My name is Ava.
    Call 2: What is my name?

Example output:
    Call 2 is sent by itself. It does not include "My name is Ava."
    Live replies vary.
"""

import os
import sys

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI


def main():
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    model_name = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    if not api_key or api_key == "your_openai_api_key_here":
        sys.exit("OPENAI_API_KEY is missing. Copy .env.example to .env and add your key.")

    model = ChatOpenAI(model=model_name, api_key=api_key, temperature=0)

    first_call = [HumanMessage(content="My name is Ava.")]
    second_call = [HumanMessage(content="What is my name?")]

    print("Lesson: Conversation without history")
    print("Call 1 sends:", first_call[0].content)
    print("Call 1 reply:", model.invoke(first_call).content)
    print("Call 2 sends:", second_call[0].content)
    print("Call 2 reply:", model.invoke(second_call).content)
    print("Call 2 does not include the name from call 1.")


if __name__ == "__main__":
    main()
