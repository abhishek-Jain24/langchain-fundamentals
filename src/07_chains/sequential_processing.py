"""Sequential processing

Some tasks need two model calls. The first writes a definition.
The second turns that definition into a quiz question.
The | operator passes the first result into the second step.

Run from the project root:
    python src/07_chains/sequential_processing.py

Example input:
    topic = "a variable"

Example output:
    A definition, then a quiz question. Live wording varies.
"""

import os
import sys

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI


def as_quiz_input(definition):
    """The second prompt reads a dictionary key named definition."""
    return {"definition": definition}


def main():
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    model_name = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    if not api_key or api_key == "your_openai_api_key_here":
        sys.exit("OPENAI_API_KEY is missing. Copy .env.example to .env and add your key.")

    model = ChatOpenAI(model=model_name, api_key=api_key, temperature=0)
    parser = StrOutputParser()
    define_prompt = ChatPromptTemplate.from_messages([
        ("human", "Define {topic} for a beginner in one sentence."),
    ])
    quiz_prompt = ChatPromptTemplate.from_messages([
        ("human", "Write one short quiz question about this definition: {definition}"),
    ])

    pipeline = define_prompt | model | parser | as_quiz_input | quiz_prompt | model | parser
    quiz = pipeline.invoke({"topic": "a variable"})

    print("Lesson: Sequential processing")
    print("Quiz question:", quiz)


if __name__ == "__main__":
    main()
