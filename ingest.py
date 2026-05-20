from chromadb import PersistentClient

# =========================================
# KNOWLEDGE DATASET
# =========================================
AI_KNOWLEDGE = [
    {
        "id": "llm_1",
        "text": "A Large Language Model (LLM) is an AI system trained on massive text data. It learns language patterns and can generate human-like responses, answer questions, summarize text, write code, and more.",
        "topic": "LLMs"
    },
    {
        "id": "llm_2",
        "text": "LLMs are built using Transformer architectures which rely on self-attention mechanisms to understand relationships between words in a sentence.",
        "topic": "LLMs"
    },
    {
        "id": "rag_1",
        "text": "RAG (Retrieval-Augmented Generation) improves LLMs by retrieving relevant external knowledge before generating responses.",
        "topic": "RAG"
    },
    {
        "id": "rag_2",
        "text": "A RAG pipeline includes ingestion, embedding, storage in vector DB, and retrieval at query time.",
        "topic": "RAG"
    },
    {
        "id": "vector_1",
        "text": "Vector databases store embeddings that represent semantic meaning of text, enabling similarity search instead of keyword search.",
        "topic": "Vector DB"
    },
]

# =========================================
# BUILD FUNCTION
# =========================================
def build_db(path="./chroma_db", collection_name="ai_knowledge"):
    client = PersistentClient(path=path)

    # SAFE RESET
    try:
        client.delete_collection(collection_name)
    except:
        pass

    collection = client.create_collection(
        name=collection_name,
        metadata={"hnsw:space": "cosine"}
    )

    collection.add(
        ids=[item["id"] for item in AI_KNOWLEDGE],
        documents=[item["text"] for item in AI_KNOWLEDGE],
        metadatas=[{"topic": item["topic"]} for item in AI_KNOWLEDGE]
    )

    print(f"✅ Knowledge base built with {len(AI_KNOWLEDGE)} chunks")

# =========================================
# RUN DIRECTLY
# =========================================
if __name__ == "__main__":
    build_db()
