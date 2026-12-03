"""Simple chain

A chain connects steps with the | operator.
This chain fills a prompt, calls the model, and reads the text.

Run from the project root:
    python src/07_chains/simple_chain.py

Example input:
    topic = "a function"

Example output:
    One sentence about a function. Live wording varies.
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
        ("system", "You are a patient Python tutor. Answer in one sentence."),
        ("human", "Explain {topic}."),
    ])
    model = ChatOpenAI(model=model_name, api_key=api_key, temperature=0)
    chain = prompt | model | StrOutputParser()

    print("Lesson: Simple chain")
    print("Answer:", chain.invoke({"topic": "a function"}))


if __name__ == "__main__":
    main()
