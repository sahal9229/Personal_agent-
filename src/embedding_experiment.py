import chromadb
from sentence_transformers import SentenceTransformer


# 1. Load our embedding model
embedding_model = SentenceTransformer("BAAI/bge-small-en-v1.5")


# 2. Our sample memories
memories = [
    "I prefer Python for programming.",
    "Python is my favourite programming language.",
    "I am learning LangGraph.",
    "The weather is rainy today.",
]


# 3. Generate embeddings
memory_embeddings = embedding_model.encode(
    memories,
    normalize_embeddings=True
)


# 4. Create persistent Chroma client
client = chromadb.PersistentClient(
    path="./chroma_db"
)


# 5. Create or retrieve collection
collection = client.get_or_create_collection(
    name="personal_agent_memories",
    metadata={"hnsw:space": "cosine"}
)


# 6. Store memories inside Chroma
collection.upsert(
    ids=["memory_1", "memory_2", "memory_3", "memory_4"],
    documents=memories,
    embeddings=memory_embeddings.tolist(),
    metadatas=[
        {"category": "preference"},
        {"category": "preference"},
        {"category": "learning"},
        {"category": "general"},
    ]
)


print("Memories stored successfully!")
print("Total records:", collection.count())


# 7. Search query
query = "What programming language do I prefer?"


# Generate query embedding
query_embedding = embedding_model.encode(
    "Represent this sentence for searching relevant passages: " + query,
    normalize_embeddings=True
)


# 8. Search ChromaDB
results = collection.query(
    query_embeddings=[query_embedding.tolist()],
    n_results=2
)


# 9. Display results
print("\nQuery:", query)
print("\nRetrieved memories:")

for document, distance in zip(
    results["documents"][0],
    results["distances"][0]
):
    similarity = 1 - distance

    print(f"Similarity: {similarity:.4f}")
    print(f"Memory: {document}")
    print("-" * 40)