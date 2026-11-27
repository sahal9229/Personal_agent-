from memory import retrieve_memories


# Retrieve all memories
memories = retrieve_memories()

print("ALL MEMORIES")
print("=" * 40)

for memory in memories:
    memory_id, content, category, created_at = memory

    print(f"ID: {memory_id}")
    print(f"Content: {content}")
    print(f"Category: {category}")
    print("-" * 30)


# Retrieve only preferences
preferences = retrieve_memories(category="preference")

print("\nUSER PREFERENCES")
print("=" * 40)

for memory in preferences:
    print(memory[1])