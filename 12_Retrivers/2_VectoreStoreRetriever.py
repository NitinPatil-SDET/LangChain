"""
Vector Store Retriever Example
------------------------------

Definition:
A Vector Store Retriever is a LangChain component that understands the
meaning of a user's query and retrieves the most relevant documents from
a vector database.

Working flow:
User Query -> Query Embedding -> Vector Comparison -> Relevant Documents
"""

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings


# =============================================================================
# 1. CONFIGURATION
# =============================================================================

# Name of the locally installed Ollama embedding model.
EMBEDDING_MODEL = "nomic-embed-text:latest"

# Directory where Chroma will permanently save the vector database.
PERSIST_DIRECTORY = "12_Retrivers/vector_store"

# Logical collection name inside the Chroma vector database.
COLLECTION_NAME = "ai_docs"


# =============================================================================
# 2. CREATE SAMPLE DOCUMENTS
# =============================================================================

# Document stores the main text in page_content and additional information
# such as the topic in metadata.
documents = [
    Document(
        page_content=(
            "LangChain helps developers build LLM applications easily."
        ),
        metadata={
            "topic": "LangChain",
        },
    ),

    Document(
        page_content=(
            "Chroma is a vector database optimized for LLM-based search."
        ),
        metadata={
            "topic": "Chroma",
        },
    ),

    Document(
        page_content=(
            "Ollama allows developers to download and run language models "
            "locally on their computers."
        ),
        metadata={
            "topic": "Ollama",
        },
    ),

    Document(
        page_content=(
            "An embedding model converts text into numerical vectors that "
            "represent the semantic meaning of the text."
        ),
        metadata={
            "topic": "Embeddings",
        },
    ),

    Document(
        page_content=(
            "A vector store saves document embeddings and searches for "
            "documents based on semantic similarity."
        ),
        metadata={
            "topic": "Vector Store",
        },
    ),

    Document(
        page_content=(
            "A retriever accepts a user query and returns the most relevant "
            "documents from a connected data source."
        ),
        metadata={
            "topic": "Retriever",
        },
    ),

    Document(
        page_content=(
            "Retrieval-Augmented Generation combines relevant retrieved "
            "documents with an LLM to generate a context-based answer."
        ),
        metadata={
            "topic": "RAG",
        },
    ),
]


# Assign a fixed and unique ID to every document.
document_ids = [
    "doc1",
    "doc2",
    "doc3",
    "doc4",
    "doc5",
    "doc6",
    "doc7",
]


# =============================================================================
# 3. INITIALIZE THE LOCAL OLLAMA EMBEDDING MODEL
# =============================================================================

# OllamaEmbeddings converts documents and user queries into numerical vectors.
embeddings = OllamaEmbeddings(
    model=EMBEDDING_MODEL,
)


# =============================================================================
# 4. OPEN OR CREATE THE CHROMA VECTOR STORE
# =============================================================================

# Chroma stores documents, metadata, document IDs, and embeddings.
#
# If this collection already exists, Chroma opens it.
# Otherwise, Chroma creates a new collection.
vector_store = Chroma(
    collection_name=COLLECTION_NAME,
    embedding_function=embeddings,
    persist_directory=PERSIST_DIRECTORY,
)


# =============================================================================
# 5. ADD DOCUMENTS WITHOUT CREATING DUPLICATES
# =============================================================================

# Check whether the document IDs already exist in Chroma.
existing_data = vector_store.get(
    ids=document_ids,
    include=["metadatas"],
)

existing_ids = set(existing_data.get("ids", []))

# Prepare lists containing only new documents.
new_documents = []
new_document_ids = []

for document_id, document in zip(document_ids, documents):
    if document_id not in existing_ids:
        new_documents.append(document)
        new_document_ids.append(document_id)


# Add only documents that are not already stored.
if new_documents:
    vector_store.add_documents(
        documents=new_documents,
        ids=new_document_ids,
    )

    print(
        f"{len(new_documents)} document(s) added successfully "
        "to the Chroma vector store."
    )
else:
    print(
        "All documents already exist in Chroma. "
        "No duplicate documents were added."
    )


# =============================================================================
# 6. CONVERT THE VECTOR STORE INTO A RETRIEVER
# =============================================================================

# as_retriever() creates a Retriever interface over the Chroma vector store.
#
# search_type="similarity":
#     Finds documents based on semantic similarity.
#
# k=2:
#     Returns the two documents most relevant to the query.
retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={
        "k": 2,
    },
)


# =============================================================================
# 7. DEFINE THE USER QUERY
# =============================================================================

query = ""


# =============================================================================
# 8. RETRIEVE THE MOST RELEVANT DOCUMENTS
# =============================================================================

# invoke() sends the query to the retriever and returns Document objects.
results = retriever.invoke(query)


# =============================================================================
# 9. DISPLAY THE RETRIEVED DOCUMENTS
# =============================================================================

print("\n" + "=" * 80)
print("VECTOR STORE RETRIEVER RESULTS")
print("=" * 80)
print(f"Query: {query}")
print(f"Number of results: {len(results)}")


if results:
    for rank, doc in enumerate(results, start=1):
        print(f"\n{'-' * 30} RESULT {rank} {'-' * 30}")

        print("Document ID:", doc.id)
        print("Topic:", doc.metadata.get("topic", "Not available"))
        print("Content:", doc.page_content)
else:
    print("No relevant documents were found.")


print("\nRetriever execution completed successfully.")
