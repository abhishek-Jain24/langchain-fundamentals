"""Learning assistant

A small tutor built from a chat prompt, a chat model, and a string parser.
It answers one beginner question. It does not remember earlier questions.

Run from the project root:
    python src/09_mini_project/learning_assistant.py

Example input:
    What is a variable?

Example output:
    A short explanation with an example. Live wording varies.
"""

import os
import sys

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI


def main():
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    model_name = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    if not api_key or api_key == "your_openai_api_key_here":
        sys.exit("OPENAI_API_KEY is missing. Copy .env.example to .env and add your key.")

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You teach programming to beginners. Use simple words and one short example.",
        ),
        ("human", "{question}"),
    ])
    model = ChatOpenAI(model=model_name, api_key=api_key, temperature=0)
    chain = prompt | model | StrOutputParser()

    question = "What is a variable?"
    print("Lesson: Learning assistant")
    print("Question:", question)
    print("Answer:", chain.invoke({"question": question}))


if __name__ == "__main__":
    main()
