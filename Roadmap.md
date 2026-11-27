content = """# Personal AI Agent — Roadmap

## 1. Agent Foundation *(completed / in progress)*
Groq connection, message loop, conversation history, SQLite persistence.

## 2. Memory Architecture
Semantic, episodic, working, and conversational memory.

## 3. Memory Extraction
Use LLM to identify which information should become a memory.

## 4. Vector Database (VDB)
Embeddings, similarity search, storing memories, retrieving top-k results.

## 5. Memory Retrieval Pipeline
Retrieve relevant memories and inject them into the LLM context.

## 6. Memory Management
Duplicate detection, updates, deletion, metadata, timestamps, confidence.

## 7. Tool-Calling Agent
Agent decides whether to answer, recall memory, or execute a tool.

## 8. Agent Control Loop
Tool calls, observations, retries, termination, and state.

## 9. Task Planning
Decomposition, sequential/conditional workflows, replanning.

## 10. LangGraph
Nodes, edges, conditional routing, state, checkpoints.

## 11. Reliability and Evaluation
Tool validation, errors, memory retrieval quality, agent evaluation.

## 12. MCP
Connect our completed agent to standardized external tool servers.

---

## What We Will Build Next

Our next practical will be this **memory pipeline**:

### Memory Write & Retrieval Flow

```mermaid
flowchart TD
    subgraph Write_Path["Memory Ingestion & Storage"]
        A["User conversation"] --> B["Groq Memory Extractor"]
        B --> C["Extract useful facts"]
        C --> D["Embedding Model"]
        D --> E[("Chroma Vector Database")]
    end

    subgraph Read_Path["Memory Retrieval & Response"]
        F["New user question"] --> G["Create query embedding"]
        G --> H["Similarity Search"]
        E -.-> H
        H --> I["Relevant memories"]
        I --> J["Build LLM context"]
        J --> K["Groq"]
        K --> L["Response"]
    end