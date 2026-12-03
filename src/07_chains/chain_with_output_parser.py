"""Chain with an output parser

This chain ends with JsonOutputParser, so the result is a dictionary.
The parser reads the model's text. It does not ask the provider for
structured fields. That is the structured-output lesson.

Run from the project root:
    python src/07_chains/chain_with_output_parser.py

Example input:
    topic = "a list"

Example output:
    A dictionary with term and definition. Live wording varies.
"""

import os
import sys

from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI


def main():
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    model_name = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    if not api_key or api_key == "your_openai_api_key_here":
        sys.exit("OPENAI_API_KEY is missing. Copy .env.example to .env and add your key.")

    parser = JsonOutputParser()
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "Reply with JSON only. Use the keys term and definition.\n{format_instructions}",
        ),
        ("human", "Create a glossary entry for {topic}."),
    ])
    model = ChatOpenAI(model=model_name, api_key=api_key, temperature=0)
    chain = prompt | model | parser
    result = chain.invoke({
        "topic": "a list",
        "format_instructions": parser.get_format_instructions(),
    })

    print("Lesson: Chain with an output parser")
    print("Parsed result:", result)


if __name__ == "__main__":
    main()
