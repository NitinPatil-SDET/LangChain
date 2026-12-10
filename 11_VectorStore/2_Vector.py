"""
Cricket Vector Store Example using LangChain, Chroma, and Ollama.

This program demonstrates how to:

1. Create LangChain Document objects.
2. Generate embeddings using a local Ollama embedding model.
3. Store documents permanently in a Chroma vector database.
4. retrieve an exact document by ID.
5. Perform similarity searches.
6. Run multiple test queries.
7. Update an existing document.
8. Validate the document before and after the update.
"""

"""
Component and Function Definitions
----------------------------------

Document:
    Stores text in the `page_content` attribute and related information
    in the `metadata` dictionary.

OllamaEmbeddings:
    Converts text into numerical vectors using a locally installed
    Ollama embedding model.

ChatOllama:
    Connects LangChain to a locally installed Ollama chat model for
    generating responses.

Chroma:
    Stores documents, metadata, and embeddings for semantic similarity
    searches.

add_documents():
    Generates embeddings and adds documents to the vector store.

get():
    Retrieves stored document IDs, content, metadata, or embeddings
    directly from the Chroma vector store.

get_by_ids():
    Retrieves specific documents using their unique document IDs.

similarity_search_with_score():
    Retrieves semantically similar documents along with their
    distance scores.

update_documents():
    Updates the content, metadata, and embedding of an existing document
    while retaining the same document ID.

k=2:
    Returns the two documents that are most similar to the search query.
"""

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_ollama import ChatOllama, OllamaEmbeddings


# =============================================================================
# 1. CONFIGURATION
# =============================================================================

# Name of the local Ollama embedding model.
EMBEDDING_MODEL = "nomic-embed-text:latest"

# Name of the local Ollama chat model.
CHAT_MODEL = "qwen3-vl:8b"

# Directory where Chroma will permanently save the vector database.
PERSIST_DIRECTORY = "11_VectorStore"

# Logical collection name inside the Chroma vector database.
COLLECTION_NAME = "cricket_docs"


# =============================================================================
# 2. INITIALIZE OLLAMA MODELS
# =============================================================================

# OllamaEmbeddings converts text into numerical vectors that represent meaning.
embeddings = OllamaEmbeddings(
    model=EMBEDDING_MODEL,
)


# ChatOllama connects LangChain to the locally installed Ollama chat model.
#
# Note:
# The LLM is initialized for future RAG or question-answering functionality.
# It is not required for adding documents or performing similarity searches.
llm = ChatOllama(
    model=CHAT_MODEL,
    temperature=0,
)


# =============================================================================
# 3. CREATE LANGCHAIN DOCUMENTS
# =============================================================================

# Document stores the main text in page_content and additional information
# such as source and topic inside metadata.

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


# Store all Document objects in one list.
documents = [doc1, doc2, doc3, doc4, doc5]

# Assign a fixed and unique ID to every document.
document_ids = ["doc1", "doc2", "doc3", "doc4", "doc5"]


# =============================================================================
# 4. OPEN OR CREATE THE CHROMA VECTOR STORE
# =============================================================================

# Chroma is a vector database that stores documents, metadata, and embeddings.
#
# If the collection already exists, Chroma opens it.
# If it does not exist, Chroma creates it.
vector_store = Chroma(
    collection_name=COLLECTION_NAME,
    embedding_function=embeddings,
    persist_directory=PERSIST_DIRECTORY,
)


# =============================================================================
# 5. ADD DOCUMENTS WITHOUT CREATING DUPLICATES
# =============================================================================

# Check which document IDs already exist in the collection.
existing_data = vector_store.get(
    ids=document_ids,
    include=["metadatas"],
)

existing_ids = set(existing_data.get("ids", []))

# Select only documents that are not already stored.
new_documents = []
new_document_ids = []

for document_id, document in zip(document_ids, documents):
    if document_id not in existing_ids:
        new_document_ids.append(document_id)
        new_documents.append(document)


# Add only new documents to prevent duplicate records on repeated executions.
if new_documents:
    vector_store.add_documents(
        documents=new_documents,
        ids=new_document_ids,
    )

    print(
        f"{len(new_documents)} new document(s) added successfully."
    )
else:
    print("All documents already exist. No duplicate documents were added.")


# =============================================================================
# 6. DISPLAY ALL STORED DOCUMENTS
# =============================================================================

# get() retrieves stored data directly, without performing similarity search.
#
# Embeddings are intentionally excluded here because printing complete vectors
# produces a very large and difficult-to-read output.
stored_data = vector_store.get(
    include=["documents", "metadatas"],
)

stored_ids = stored_data.get("ids", [])
stored_documents = stored_data.get("documents", [])
stored_metadatas = stored_data.get("metadatas", [])

print("\n" + "=" * 80)
print("ALL DOCUMENTS STORED IN CHROMA")
print("=" * 80)

for document_id, page_content, metadata in zip(
    stored_ids,
    stored_documents,
    stored_metadatas,
):
    print(f"\nDocument ID : {document_id}")
    print(f"Topic       : {metadata.get('topic', 'Not available')}")
    print(f"Source      : {metadata.get('source', 'Not available')}")
    print(f"Content     : {page_content}")
    print("-" * 80)


# =============================================================================
# 7. RETRIEVE ONLY DOC1 BY ITS EXACT ID
# =============================================================================

# get_by_ids() retrieves exact documents using their stored unique IDs.
doc1_result = vector_store.get_by_ids(["doc1"])

print("\n" + "=" * 80)
print("EXACT DOCUMENT LOOKUP: doc1")
print("=" * 80)

if doc1_result:
    retrieved_doc1 = doc1_result[0]

    print("Document ID :", retrieved_doc1.id)
    print("Topic       :", retrieved_doc1.metadata.get("topic"))
    print("Source      :", retrieved_doc1.metadata.get("source"))
    print("Content     :", retrieved_doc1.page_content)
else:
    print("Document with ID 'doc1' was not found.")


# =============================================================================
# 8. RUN A SINGLE SIMILARITY SEARCH
# =============================================================================

# Similarity search retrieves documents whose meaning is closest to the query.
single_query = "Explain the different formats of cricket."

# k=3 means return the three closest matching documents.
single_results = vector_store.similarity_search_with_score(
    query=single_query,
    k=3,
)

print("\n" + "=" * 80)
print("SINGLE SIMILARITY SEARCH")
print("=" * 80)
print("Query:", single_query)

if single_results:
    for rank, (document, score) in enumerate(single_results, start=1):
        print(f"\nRank             : {rank}")
        print(f"Document ID      : {document.id}")
        print(f"Topic            : {document.metadata.get('topic')}")
        print(f"Distance score   : {score:.4f}")
        print(f"Source           : {document.metadata.get('source')}")
        print(f"Content          : {document.page_content}")
        print("-" * 80)
else:
    print("No similar documents were found.")


# =============================================================================
# 9. RUN MULTIPLE TEST QUERIES
# =============================================================================

# Each query is designed to match one particular cricket document.
test_queries = [
    "Which cricket format can last up to five days?",
    "Which cricket format has 50 overs per team?",
    "Which cricket format has only 20 overs?",
    "What is a franchise-based cricket league in India?",
    "How many players are there in a cricket team?",
]


print("\n" + "=" * 80)
print("MULTIPLE SIMILARITY SEARCH TESTS")
print("=" * 80)

for test_query in test_queries:
    print("\n" + "=" * 80)
    print("Query:", test_query)
    print("=" * 80)

    # Retrieve the two documents closest in meaning to the current query.
    query_results = vector_store.similarity_search_with_score(
        query=test_query,
        k=2,
    )

    if query_results:
        for rank, (document, score) in enumerate(query_results, start=1):
            print(
                f"{rank}. ID: {document.id} "
                f"| Topic: {document.metadata.get('topic')} "
                f"| Distance score: {score:.4f}"
            )
    else:
        print("No matching documents were found.")


# =============================================================================
# 10. CREATE THE UPDATED VERSION OF DOC1
# =============================================================================

# This document contains the new content and metadata for doc1.
#
# It remains about Cricket Basics instead of copying the Test Cricket content
# from doc2.
updated_doc1 = Document(
    page_content=(
        "Cricket is played between two teams of eleven players. "
        "Each team normally includes batters, bowlers, all-rounders, and "
        "a wicketkeeper. The batting team scores runs, while the fielding "
        "team attempts to dismiss the batters and limit the total score."
    ),
    metadata={
        "source": "https://www.icc-cricket.com/",
        "topic": "Updated Cricket Basics",
        "status": "updated",
    },
)


# =============================================================================
# 11. DISPLAY DOC1 BEFORE UPDATE
# =============================================================================

before_update = vector_store.get_by_ids(["doc1"])

print("\n" + "=" * 80)
print("DOC1 BEFORE UPDATE")
print("=" * 80)

if before_update:
    old_doc1 = before_update[0]

    print("Document ID :", old_doc1.id)
    print("Topic       :", old_doc1.metadata.get("topic"))
    print("Source      :", old_doc1.metadata.get("source"))
    print("Content     :", old_doc1.page_content)
else:
    print("Document with ID 'doc1' was not found before the update.")


# =============================================================================
# 12. UPDATE DOC1
# =============================================================================

# update_documents() replaces the existing document content, metadata,
# and embedding while preserving the same document ID.
if before_update:
    vector_store.update_documents(
        ids=["doc1"],
        documents=[updated_doc1],
    )

    print("\ndoc1 updated successfully.")
else:
    # If doc1 does not exist, add it as a new document.
    vector_store.add_documents(
        documents=[updated_doc1],
        ids=["doc1"],
    )

    print("\ndoc1 did not exist, so it was added as a new document.")


# =============================================================================
# 13. DISPLAY DOC1 AFTER UPDATE
# =============================================================================

after_update = vector_store.get_by_ids(["doc1"])

print("\n" + "=" * 80)
print("DOC1 AFTER UPDATE")
print("=" * 80)

if after_update:
    new_doc1 = after_update[0]

    print("Document ID :", new_doc1.id)
    print("Topic       :", new_doc1.metadata.get("topic"))
    print("Source      :", new_doc1.metadata.get("source"))
    print("Status      :", new_doc1.metadata.get("status"))
    print("Content     :", new_doc1.page_content)
else:
    print("Document with ID 'doc1' was not found after the update.")


# =============================================================================
# 14. VALIDATE THE UPDATED DOCUMENT USING SIMILARITY SEARCH
# =============================================================================

# This query should return the updated Cricket Basics document near the top.
validation_query = (
    "What roles are included in a cricket team of eleven players?"
)

validation_results = vector_store.similarity_search_with_score(
    query=validation_query,
    k=2,
)

print("\n" + "=" * 80)
print("SIMILARITY SEARCH AFTER DOC1 UPDATE")
print("=" * 80)
print("Query:", validation_query)

if validation_results:
    for rank, (document, score) in enumerate(
        validation_results,
        start=1,
    ):
        print(f"\nRank           : {rank}")
        print(f"Document ID    : {document.id}")
        print(f"Topic          : {document.metadata.get('topic')}")
        print(f"Distance score : {score:.4f}")
        print(f"Content        : {document.page_content}")
        print("-" * 80)
else:
    print("No matching documents were found.")


print("\nProgram completed successfully.")
