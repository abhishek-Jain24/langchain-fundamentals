"""Session-based memory

The same chain can keep a separate history for each session id.
student-1 and student-2 do not read each other's messages.

RunnableWithMessageHistory asks get_history for the list that matches
the session id. Each list is an InMemoryChatMessageHistory.
Those lists are lost when this program ends.
The ChatOpenAI call needs an API key and can cost a small amount.

Run from the project root:
    python src/06_memory/session_based_memory.py

Example input:
    student-1 says blue, then asks for the color.
    student-2 says green, then asks for the color.

Example output:
    Each follow-up sees only that session's earlier message.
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
        ("system", "You are a patient tutor. Use only this session's history. Answer in one sentence."),
        MessagesPlaceholder("history"),
        ("human", "{question}"),
    ])
    chain = prompt | model | StrOutputParser()

    # Changing the session id returns a different history object.
    histories = {}

    def get_history(session_id):
        if session_id not in histories:
            histories[session_id] = InMemoryChatMessageHistory()
        return histories[session_id]

    with_history = RunnableWithMessageHistory(
        chain,
        get_history,
        input_messages_key="question",
        history_messages_key="history",
    )

    print("Lesson: Session-based memory")
    student_1 = {"configurable": {"session_id": "student-1"}}
    student_2 = {"configurable": {"session_id": "student-2"}}

    print("student-1:", with_history.invoke(
        {"question": "My favorite color is blue."},
        config=student_1,
    ))
    print("student-1:", with_history.invoke(
        {"question": "What is my favorite color?"},
        config=student_1,
    ))
    print("student-2:", with_history.invoke(
        {"question": "My favorite color is green."},
        config=student_2,
    ))
    print("student-2:", with_history.invoke(
        {"question": "What is my favorite color?"},
        config=student_2,
    ))

    print("student-1 messages:", len(get_history("student-1").messages))
    print("student-2 messages:", len(get_history("student-2").messages))
    print("These histories are cleared when the program exits.")


if __name__ == "__main__":
    main()
