from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter

# Step 1: Load the PDF
loader = PyPDFLoader(
    r"9_Loaders\Book\dl-curriculum.pdf"
)

documents = loader.load()

# Step 2: Configure the character-based text splitter
text_splitter = CharacterTextSplitter(
    separator="",
    chunk_size=100,
    chunk_overlap=50,
    length_function=len
)

# Step 3: Split PDF documents into chunks
chunks = text_splitter.split_documents(documents)

# Step 4: Display result
print(f"Total PDF pages: {len(documents)}")
print(f"Total chunks created: {len(chunks)}")

for index, chunk in enumerate(chunks, start=1):
    print("\n" + "=" * 70)
    print(f"Chunk Number: {index}")
    print(f"Chunk Length: {len(chunk.page_content)}")
    print(f"Metadata: {chunk.metadata}")
    print("-" * 70)
    print(chunk.page_content)
    if index >= 3:  # Limit output to first 3 chunks for brevity
        break
