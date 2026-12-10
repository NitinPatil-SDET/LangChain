from langchain_ollama import ChatOllama, OllamaEmbeddings


# ---------------------------------------------------------
# 1. Test the Qwen chat model
# ---------------------------------------------------------
llm = ChatOllama(
    model="qwen3-vl:8b",
    temperature=0
)

response = llm.invoke("Explain RAG in simple language.")

print("LLM Response:")
print(response.content)


# ---------------------------------------------------------
# 2. Test the Nomic embedding model
# ---------------------------------------------------------
embeddings = OllamaEmbeddings(
    model="nomic-embed-text:latest"
)

vector = embeddings.embed_query(
    "AutomationEdge is an enterprise automation platform."
)

print("\nEmbedding Test:")
print("Vector dimensions:", len(vector))
print("First 5 values:", vector[:5])
