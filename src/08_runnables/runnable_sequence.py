"""Runnable sequence

The chain lesson connects steps with |.
This lesson names the object that operator creates.

RunnableSequence(prompt, model, parser) runs those steps in order.
prompt | model | parser builds a RunnableSequence too.
Both return the parser's text for the same input.

Run from the project root:
    python src/08_runnables/runnable_sequence.py

Example input:
    {"topic": "a loop"}

Example output:
    Both objects are a RunnableSequence.
    Both results are one sentence. Live wording can vary between calls.
"""

import os
import sys

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableSequence
from langchain_openai import ChatOpenAI


def main():
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    model_name = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    if not api_key or api_key == "your_openai_api_key_here":
        sys.exit("OPENAI_API_KEY is missing. Copy .env.example to .env and add your key.")

    prompt = ChatPromptTemplate.from_messages([
        ("human", "Explain {topic} to a beginner in one short sentence."),
    ])
    model = ChatOpenAI(model=model_name, api_key=api_key, temperature=0)
    parser = StrOutputParser()

    # These steps run in order: fill the prompt, call the model, then read the text.
    sequence = RunnableSequence(prompt, model, parser)
    # The | operator is the short way to build that same RunnableSequence.
    piped = prompt | model | parser

    topic = {"topic": "a loop"}
    from_sequence = sequence.invoke(topic)
    from_pipe = piped.invoke(topic)

    print("Lesson: Runnable sequence")
    print("RunnableSequence(...) and the | operator build the same kind of sequence.")
    print("RunnableSequence class:", type(sequence).__name__)
    print("| operator class:", type(piped).__name__)
    print("Input: {'topic': 'a loop'}")
    print("Output:", from_sequence)
    print("| output:", from_pipe)


if __name__ == "__main__":
    main()
