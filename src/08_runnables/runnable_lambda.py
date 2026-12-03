"""Runnable lambda

RunnableLambda wraps a normal Python function so it can be a chain step.
invoke() calls the function. The return value is the step's output.

Run from the project root:
    python src/08_runnables/runnable_lambda.py

This lesson does not call a model, so it does not need an API key.

Example input:
    "  variables  "

Example output:
    Lesson topic: variables
"""

from langchain_core.runnables import RunnableLambda


def label_topic(topic):
    """Trim the topic and add a short label."""
    return "Lesson topic: " + topic.strip()


def main():
    label = RunnableLambda(label_topic)
    raw_topic = "  variables  "

    print("Lesson: Runnable lambda")
    print("Input:", repr(raw_topic))
    print("Output:", label.invoke(raw_topic))


if __name__ == "__main__":
    main()
