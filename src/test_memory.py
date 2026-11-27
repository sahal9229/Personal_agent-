from memory import initialize_db, save_memory

initialize_db()

save_memory(
    content="User prefers Python",
    category="preference"
)

save_memory(
    content="User is learning Agentic AI",
    category="learning"
)

print("Memories saved successfully!")
