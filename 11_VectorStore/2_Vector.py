from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from langchain_ollama import ChatOllama, OllamaEmbeddings

embeddings = OllamaEmbeddings(
    model="nomic-embed-text:latest"
)

llm = ChatOllama(
    model="qwen3-vl:8b",
    temperature=0
)

doc1 = Document(
    page_content=(
        "Cricket is a team sport played between two teams of eleven players. "
        "The batting team tries to score runs, while the bowling and fielding "
        "team tries to dismiss the batters."
    ),
    metadata={
        "source": "https://www.icc-cricket.com/",
        "topic": "Cricket Basics"
    }
)

doc2 = Document(
    page_content=(
        "Test cricket is the longest format of cricket. A Test match can last "
        "up to five days, and each team normally gets two innings to bat."
    ),
    metadata={
        "source": "https://www.icc-cricket.com/",
        "topic": "Test Cricket"
    }
)

doc3 = Document(
    page_content=(
        "One Day International cricket is played with a limit of 50 overs "
        "per team. The team that scores the most runs wins the match."
    ),
    metadata={
        "source": "https://www.icc-cricket.com/",
        "topic": "ODI Cricket"
    }
)

doc4 = Document(
    page_content=(
        "Twenty20 cricket is a shorter format in which each team plays a "
        "maximum of 20 overs. It is known for fast scoring, aggressive batting, "
        "and matches that usually finish within a few hours."
    ),
    metadata={
        "source": "https://www.icc-cricket.com/",
        "topic": "T20 Cricket"
    }
)

doc5 = Document(
    page_content=(
        "The Indian Premier League is a professional Twenty20 cricket league "
        "featuring franchise-based teams. It brings together Indian and "
        "international cricket players."
    ),
    metadata={
        "source": "https://www.iplt20.com/",
        "topic": "Indian Premier League"
    }
)


# Store all documents in a list for vector database or RAG processing
documents = [doc1, doc2, doc3, doc4, doc5]


vector_store = Chroma(
    embedding_function=embeddings,
    persist_directory="vector_store",
    collection_name="cricket_docs"
)

vector_store.add_documents(documents)


vector_store.get(include=["metadatas", "embeddings", "documents"])
