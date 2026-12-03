"""Runnable parallel

RunnableParallel runs independent steps on the same input.
It returns a dictionary of their results.
These two steps are plain Python, so the output is fixed.

Run from the project root:
    python src/08_runnables/runnable_parallel.py

This lesson does not call a model, so it does not need an API key.

Example input:
    langchain fundamentals

Example output:
    {'uppercase': 'LANGCHAIN FUNDAMENTALS', 'word_count': 2}
"""

from langchain_core.runnables import RunnableLambda, RunnableParallel


def uppercase(text):
    """Return the text in capital letters."""
    return text.upper()


def word_count(text):
    """Count the words in the text."""
    return len(text.split())


def main():
    parallel = RunnableParallel(
        uppercase=RunnableLambda(uppercase),
        word_count=RunnableLambda(word_count),
    )
    text = "langchain fundamentals"
    result = parallel.invoke(text)

    print("Lesson: Runnable parallel")
    print("Input:", text)
    print("Output:", result)


if __name__ == "__main__":
    main()
