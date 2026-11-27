import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

from src.memory import initialize_db, save_message, load_messages
load_dotenv()

model = ChatGroq(
    model = 'openai/gpt-oss-120b',
    temperature=0
)

SESSION_ID = "default"

initialize_db()

# conversation memory

# Load previous conversation from database
stored_messages = load_messages(SESSION_ID)

messages = [
    SystemMessage(
        content= 'You are a halpful Ai assistant. Answer clearly and simply'
    )
]

# Reconstruct LangChain conversation messages
for role, content in stored_messages:

    if role == "human":
        messages.append(HumanMessage(content=content))

    elif role == "ai":
        messages.append(AIMessage(content=content))


print("Agent memory loaded. Start chatting!")

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    # Add user message to conversation history
    human_message = HumanMessage(content=user_input)
    messages.append(human_message)

    # Save user message permanently
    save_message(SESSION_ID, "human", user_input)

    # Send conversation history to LLM
    response = model.invoke(messages)

    # Add response to conversation history
    ai_message = AIMessage(content=response.content)
    messages.append(ai_message)

    # Save AI response permanently
    save_message(SESSION_ID, "ai", response.content)

    print("\nAI:", response.content)