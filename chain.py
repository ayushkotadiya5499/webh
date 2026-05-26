import os
import sys

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI


def build_chain():
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a helpful assistant that gives concise, accurate facts.",
            ),
            (
                "user",
                "Give me the top 10 facts about {topic}. "
                "Return exactly 10 bullet points. "
                "Each fact should be short, clear, and informative.",
            ),
        ]
    )

    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    llm = ChatOpenAI(model=model, temperature=0)
    return prompt | llm | StrOutputParser()


def main() -> None:
    topic = " ".join(sys.argv[1:]).strip() if len(sys.argv) > 1 else input("Enter a topic: ").strip()

    if not topic:
        print("Please provide a topic.")
        raise SystemExit(1)

    if not os.getenv("OPENAI_API_KEY"):
        print("OPENAI_API_KEY is not set.")
        raise SystemExit(1)

    chain = build_chain()
    result = chain.invoke({"topic": topic})

    print(f"\nTop 10 facts about {topic}:\n")
    print(result)


if __name__ == "__main__":
    main()
