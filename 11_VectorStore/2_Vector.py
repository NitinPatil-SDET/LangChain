from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_ollama import ChatOllama, OllamaEmbeddings

# Initialize the local embedding and chat models.
embeddings = OllamaEmbeddings(
    model="nomic-embed-text:latest",
)

llm = ChatOllama(
    model="qwen3-vl:8b",
    temperature=0,
)

# Create cricket documents with metadata for search results.
doc1 = Document(
    page_content=(
        "Cricket is a team sport played between two teams of eleven players. "
        "The batting team tries to score runs, while the bowling and fielding "
        "team tries to dismiss the batters."
    ),
    metadata={
        "source": "https://www.icc-cricket.com/",
        "topic": "Cricket Basics",
    },
)

doc2 = Document(
    page_content=(
        "Test cricket is the longest format of cricket. A Test match can last "
        "up to five days, and each team normally gets two innings to bat."
    ),
    metadata={
        "source": "https://www.icc-cricket.com/",
        "topic": "Test Cricket",
    },
)

doc3 = Document(
    page_content=(
        "One Day International cricket is played with a limit of 50 overs "
        "per team. The team that scores the most runs wins the match."
    ),
    metadata={
        "source": "https://www.icc-cricket.com/",
        "topic": "ODI Cricket",
    },
)

doc4 = Document(
    page_content=(
        "Twenty20 cricket is a shorter format in which each team plays a "
        "maximum of 20 overs. It is known for fast scoring, aggressive batting, "
        "and matches that usually finish within a few hours."
    ),
    metadata={
        "source": "https://www.icc-cricket.com/",
        "topic": "T20 Cricket",
    },
)

doc5 = Document(
    page_content=(
        "The Indian Premier League is a professional Twenty20 cricket league "
        "featuring franchise-based teams. It brings together Indian and "
        "international cricket players."
    ),
    metadata={
        "source": "https://www.iplt20.com/",
        "topic": "Indian Premier League",
    },
)

# Group the documents before adding them to the vector store.
documents = [doc1, doc2, doc3, doc4, doc5]

# Open or create a persistent Chroma collection.
vector_store = Chroma(
    embedding_function=embeddings,
    persist_directory="vector_store",
    collection_name="cricket_docs",
)

# Add the cricket documents to the collection.
vector_store.add_documents(documents)
print("Documents added to the vector store.")

# Optional: inspect the stored documents, metadata, and embeddings.
# data = vector_store.get(include=["metadatas", "embeddings", "documents"])
# print("Vector store data:", data)

# Optional: run a single similarity search instead of the test-query loop.
# query = "Explain the different formats of cricket."
# results = vector_store.similarity_search_with_score(query=query, k=2)
#
# print("=" * 80)
# print("QUERY:")
# print(query)
# print("=" * 80)
#
# for rank, (document, score) in enumerate(results, start=1):
#     print(f"\nRank: {rank}")
#     print(f"Topic: {document.metadata.get('topic')}")
#     print(f"Similarity score: {score:.4f}")
#     print(f"Source: {document.metadata.get('source')}")
#     print(f"Content: {document.page_content}")
#     print("-" * 80)

# Run multiple natural-language queries against the collection.
test_queries = [
    "Which cricket format can last up to five days?",
    "Which cricket format has 50 overs per team?",
    "Which cricket format has only 20 overs?",
    "What is a franchise-based cricket league in India?",
    "How many players are there in a cricket team?",
]

for query in test_queries:
    print("\n" + "=" * 80)
    print(f"QUERY: {query}")
    print("=" * 80)

    # Retrieve the two most similar documents for this query.
    results = vector_store.similarity_search_with_score(query=query, k=2)

    # Display each match with its topic and similarity score.
    for rank, (document, score) in enumerate(results, start=1):
        print(
            f"{rank}. {document.metadata['topic']} "
            f"| Similarity score: {score:.4f}"
        )
