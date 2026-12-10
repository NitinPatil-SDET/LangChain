from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_core.documents import Document

# Create sample documents
documents = [
    Document(
        page_content="LangChain is a framework for building LLM applications."
    ),
    Document(
        page_content="LangChain helps developers create applications using LLMs."
    ),
    Document(
        page_content="LangChain supports chains, agents, memory, and retrievers."
    ),
    Document(
        page_content="LangChain can connect LLMs with vector databases."
    ),
    Document(
        page_content="Chroma is a vector database used for semantic search."
    )
]

# Local Ollama embedding model
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Create vector store
vector_store = Chroma.from_documents(
    documents=documents,
    embedding=embeddings
)

# Convert vector store into MMR retriever
retriever = vector_store.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 3,
        "fetch_k": 5,
        "lambda_mult": 1
    }
)

# Retrieve documents
query = "What are the features of LangChain?"

results = retriever.invoke(query)

# Print retrieved documents
for index, document in enumerate(results, start=1):
    print(f"\nDocument {index}")
    print(document.page_content)
