"""Hybrid memory

A hybrid prompt keeps two kinds of context.
The summary holds older facts. The recent messages hold the latest turns.

The summary preserves important facts after the old messages are dropped.
The recent messages preserve details that a short summary might miss.
The ChatOpenAI call needs an API key and can cost a small amount.

Run from the project root:
    python src/06_memory/hybrid_memory.py

Example input:
    Summary: the student's name is Ava.
    Recent messages: Ava wants to practice loops.
    Question: use the name and give a loop practice question.

Example output:
    One reply that uses both the summary and the recent messages.
    Live wording varies.
"""

import os
import sys

from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI


def main():
    summary = "The student's name is Ava."
    recent_messages = [
        HumanMessage(content="I want to practice loops."),
        AIMessage(content="We can write a loop that prints the numbers 1 to 3."),
    ]
    question = "Using my name, give me one practice question about that loop."
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Summary of older messages:\n{summary}"),
        MessagesPlaceholder("recent_messages"),
        ("human", "{question}"),
    ])
    messages = prompt.format_messages(
        summary=summary,
        recent_messages=recent_messages,
        question=question,
    )

    print("Lesson: Hybrid memory")
    print("Stored summary:", summary)
    print("Recent messages:")
    for message in recent_messages:
        print(" ", message.type + ":", message.content)
    print("Prompt sent to the model:")
    for message in messages:
        print(" ", message.type + ":", message.content)

    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    model_name = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    if not api_key or api_key == "your_openai_api_key_here":
        sys.exit("OPENAI_API_KEY is missing. Copy .env.example to .env and add your key.")

    model = ChatOpenAI(model=model_name, api_key=api_key, temperature=0)
    answer = model.invoke(messages)
    print("Answer:", answer.content)


if __name__ == "__main__":
    main()
