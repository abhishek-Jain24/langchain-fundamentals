"""Summary memory

A summary is a short note about older messages.
The model sees that note and the newest question, not the old messages themselves.

A real app can ask a model to update the summary after each turn.
This lesson uses a summary that is already written, so the idea stays easy to read.
The ChatOpenAI call needs an API key and can cost a small amount.

Run from the project root:
    python src/06_memory/summary_memory.py

Example input:
    Summary: Ava is learning Python loops.
    Question: What is my name, and what am I learning?

Example output:
    One sentence that uses the summary. Live wording varies.
"""

import os
import sys

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI


def main():
    summary = "The student's name is Ava. Ava is learning Python loops."
    question = "What is my name, and what am I learning?"
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Answer from this summary of older messages:\n{summary}"),
        ("human", "{question}"),
    ])
    messages = prompt.format_messages(summary=summary, question=question)

    print("Lesson: Summary memory")
    print("Stored summary:", summary)
    print("Recent messages: none. The older messages were replaced by the summary.")
    for message in messages:
        print(message.type + ":", message.content)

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
