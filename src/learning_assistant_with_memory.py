"""Learning assistant with memory

The same tutor as the previous lesson, plus a history list.
Each session id keeps its own list. The lists disappear when the
program exits.

Run from the project root:
    python src/09_mini_project/learning_assistant_with_memory.py

Example input:
    student-1 asks about a variable, then asks for a practice question.
    student-2 asks about a function.

Example output:
    student-1's second question can see the first one.
    student-2 starts with an empty history. Live replies vary.
"""

import os
import sys

from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI


def ask(chain, sessions, session_id, question):
    """Answer one question and remember it on that session only."""
    history = sessions.setdefault(session_id, [])
    print(session_id, "remembers", len(history), "messages")
    answer = chain.invoke({"history": history, "question": question})
    history.append(HumanMessage(content=question))
    history.append(AIMessage(content=answer))
    print(" Question:", question)
    print(" Answer:", answer)


def main():
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    model_name = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    if not api_key or api_key == "your_openai_api_key_here":
        sys.exit("OPENAI_API_KEY is missing. Copy .env.example to .env and add your key.")

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You teach programming to beginners. Use simple words and the session history.",
        ),
        MessagesPlaceholder("history"),
        ("human", "{question}"),
    ])
    model = ChatOpenAI(model=model_name, api_key=api_key, temperature=0)
    chain = prompt | model | StrOutputParser()
    sessions = {}

    print("Lesson: Learning assistant with memory")
    ask(chain, sessions, "student-1", "What is a variable?")
    ask(chain, sessions, "student-1", "Give me one practice question about it.")
    ask(chain, sessions, "student-2", "What is a function?")
    print("Closing the program clears both sessions.")


if __name__ == "__main__":
    main()
