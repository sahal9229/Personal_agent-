
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

from src.memory import (
    initialize_db,
    save_message,
    load_messages,
    retrieve_memories,
    save_memory,
)

from src.memory_extractor import extract_memories


# ------------------------------------------
# 1. Initialization
# ------------------------------------------

load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
)

SESSION_ID = "default"

initialize_db()


# ------------------------------------------
# 2. Load conversation history
# ------------------------------------------

stored_messages = load_messages(SESSION_ID)

conversation_history = []

for role, content in stored_messages:

    if role == "human":
        conversation_history.append(
            HumanMessage(content=content)
        )

    elif role == "ai":
        conversation_history.append(
            AIMessage(content=content)
        )


# ------------------------------------------
# 3. System instructions
# ------------------------------------------

BASE_SYSTEM_PROMPT = """
You are a helpful personal AI assistant.

Answer clearly and simply.

Use the user's memories when they are relevant
to the current question.

Do not invent personal information.

If you don't know something, say so.
"""


# ------------------------------------------
# 4. Agent loop
# ------------------------------------------

print("\nPersonal AI Agent is running!")
print("Type 'exit' to quit.")


while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        print("Agent stopped.")
        break

    if not user_input:
        continue


    # --------------------------------------
    # 5. Retrieve long-term memories
    # --------------------------------------

    stored_memories = retrieve_memories(limit=10)

    memory_context = ""

    if stored_memories:

        memory_context = "\n\nUSER MEMORIES:\n"

        for memory in stored_memories:

            memory_id, content, category, created_at = memory

            memory_context += f"- [{category}] {content}\n"


    # --------------------------------------
    # 6. Build system prompt
    # --------------------------------------

    system_message = SystemMessage(
        content=BASE_SYSTEM_PROMPT + memory_context
    )


    # --------------------------------------
    # 7. Add current user message
    # --------------------------------------

    human_message = HumanMessage(
        content=user_input
    )

    conversation_history.append(human_message)

    save_message(
        SESSION_ID,
        "human",
        user_input
    )


    # --------------------------------------
    # 8. Send context to LLM
    # --------------------------------------

    messages_for_llm = [
        system_message,
        *conversation_history,
    ]

    response = model.invoke(messages_for_llm)


    # --------------------------------------
    # 9. Display and save response
    # --------------------------------------

    ai_message = AIMessage(
        content=response.content
    )

    conversation_history.append(ai_message)

    save_message(
        SESSION_ID,
        "ai",
        response.content
    )

    print("\nAI:", response.content)


    # --------------------------------------
    # 10. Extract new memories
    # --------------------------------------

    try:

        extracted_memories = extract_memories(user_input)

        for memory in extracted_memories:

            save_memory(
                content=memory.content,
                category=memory.category,
            )

    except Exception as error:

        print(f"\nMemory extraction error: {error}")
