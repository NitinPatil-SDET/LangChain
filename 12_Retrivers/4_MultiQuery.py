from langchain_core.documents import Document
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_classic.retrievers.multi_query import MultiQueryRetriever
import logging


# --------------------------------------------------
# 1. Enable logging to see generated queries
# --------------------------------------------------
logging.basicConfig(level=logging.INFO)

logging.getLogger(
    "langchain.retrievers.multi_query"
).setLevel(logging.INFO)


# --------------------------------------------------
# 2. Create sample documents
# --------------------------------------------------
documents = [
    Document(
        page_content=(
            "LangChain is a framework for developing applications "
            "powered by large language models."
        ),
        metadata={"source": "doc1"}
    ),
    Document(
        page_content=(
            "LangChain supports chains, agents, retrievers, tools, "
            "memory, and prompt templates."
        ),
        metadata={"source": "doc2"}
    ),
    Document(
        page_content=(
            "Developers use LangChain to connect language models "
            "with external data sources and APIs."
        ),
        metadata={"source": "doc3"}
    ),
    Document(
        page_content=(
            "LangChain can be used to build Retrieval-Augmented "
            "Generation applications."
        ),
        metadata={"source": "doc4"}
    ),
    Document(
        page_content=(
            "Chroma is a vector database commonly used for "
            "semantic search and document retrieval."
        ),
        metadata={"source": "doc5"}
    )
]


# --------------------------------------------------
# 3. Initialize Ollama embedding model
# --------------------------------------------------
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)


# --------------------------------------------------
# 4. Create Chroma vector store
# --------------------------------------------------
vector_store = Chroma.from_documents(
    documents=documents,
    embedding=embeddings
)


# --------------------------------------------------
# 5. Create basic vector-store retriever
# --------------------------------------------------
base_retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)


# --------------------------------------------------
# 6. Initialize local Ollama chat model
# --------------------------------------------------
llm = ChatOllama(
    model="qwen3-vl:8b",
    temperature=0
)


# --------------------------------------------------
# 7. Create Multi-Query Retriever
# --------------------------------------------------
multi_query_retriever = MultiQueryRetriever.from_llm(
    retriever=base_retriever,
    llm=llm
)


# --------------------------------------------------
# 8. Ask the question
# --------------------------------------------------
query = "What are the benefits of using LangChain?"

results = multi_query_retriever.invoke(query)


# --------------------------------------------------
# 9. Print retrieved documents
# --------------------------------------------------
print(f"\nTotal unique documents: {len(results)}")

for index, document in enumerate(results, start=1):
    print(f"\nDocument {index}")
    print(f"Content: {document.page_content}")
    print(f"Source: {document.metadata.get('source')}")
