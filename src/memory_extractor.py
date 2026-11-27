from dotenv import load_dotenv
from langchain_groq import ChatGroq
from pydantic import BaseModel, Field
from typing import Literal

load_dotenv()


# 1. Define the structure of a memory
class MemoryItem(BaseModel):
    content: str = Field(description="A concise fact about the user")
    category: Literal[
        "profile",
        "preference",
        "goal",
        "learning",
        "project"
    ]


class MemoryExtraction(BaseModel):
    memories: list[MemoryItem]


# 2. Initialize the LLM
model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)


# 3. Make the LLM return structured data
extractor = model.with_structured_output(MemoryExtraction)


# 4. Define the extraction instruction
SYSTEM_PROMPT = """
You are a memory extraction system for a personal AI assistant.

Analyze the user's conversation and extract useful information
that could help the assistant in future conversations.

Extract:
- User profile information
- Preferences
- Goals
- Learning interests
- Ongoing projects

Rules:
- Extract only information explicitly stated by the user.
- Do not invent facts or make assumptions.
- Ignore temporary or irrelevant information.
- Do not extract greetings or ordinary small talk.
- Keep each memory concise and independently understandable.
- Avoid extracting passwords, secrets, or sensitive information.
- If no useful information exists, return an empty list.
"""


# 5. Create the extraction function
def extract_memories(conversation: str) -> list[MemoryItem]:

    response = extractor.invoke([
        ("system", SYSTEM_PROMPT),
        ("human", conversation)
    ])

    return response.memories


if __name__ == "__main__":

    conversation = """
    I am a data science student.
    I prefer Python for programming.
    Currently, I am learning Agentic AI.
    My goal is to become a machine learning engineer.
    """

    # Initialize the database
    initialize_db()

    # Extract memories using the LLM
    memories = extract_memories(conversation)

    print("\nExtracted memories:\n")

    # Save each extracted memory into SQLite
    for memory in memories:

        save_memory(
            content=memory.content,
            category=memory.category
        )

        print(f"Saved [{memory.category}]: {memory.content}")

    print("\nAll memories saved successfully!")