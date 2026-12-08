from langchain_ollama import OllamaEmbeddings
from langchain_experimental.text_splitter import SemanticChunker

# Step 1: Initialize the local Ollama embedding model
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Step 2: Initialize the semantic text splitter
text_splitter = SemanticChunker(
    embeddings=embeddings,
    breakpoint_threshold_type="percentile",
    breakpoint_threshold_amount=75
)

# Step 3: Define the sample text
sample = """
Farmers were working hard in the fields, preparing the soil and planting
seeds for the next season. The sun was bright, and the air smelled of earth
and fresh grass.

The Indian Premier League (IPL) is one of the biggest cricket leagues in the
world. People all over the world watch the matches and cheer for their
favourite teams.

Terrorism is a major danger to peace and safety. It causes harm to people and
creates fear in cities and villages. When such attacks happen, they leave
behind pain and sadness. To fight terrorism, strong laws, alert security
forces, and public support for peace and safety are required.
"""

# Step 4: Split the text and create LangChain Document objects
docs = text_splitter.create_documents([sample])

# Step 5: Print every semantic chunk
print(f"Total semantic chunks created: {len(docs)}")

for index, document in enumerate(docs, start=1):
    print("\n" + "=" * 70)
    print(f"Chunk {index}")
    print(f"Chunk length: {len(document.page_content)} characters")
    print("-" * 70)
    print(document.page_content)
