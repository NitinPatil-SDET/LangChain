from langchain_text_splitters import RecursiveCharacterTextSplitter

# Step 1: Define the text to be split
text = """
Space exploration has led to incredible scientific discoveries. From landing
on the Moon to exploring Mars, humanity continues to push the boundaries of
what's possible beyond our planet.

These missions have not only expanded our knowledge of the universe but have
also contributed to advancements in technology here on Earth. Satellite
communications, GPS, and even certain medical imaging techniques trace their
roots back to innovations driven by space programs.
"""

# Step 2: Initialize the recursive text splitter
splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
    length_function=len,
    separators=["\n\n", "\n", ". ", " ", ""] #paragraph → line → sentence → word → character.
)

# Step 3: Split the text into smaller chunks
chunks = splitter.split_text(text)

# Step 4: Print the total number of chunks
print(f"Total chunks created: {len(chunks)}")

# Step 5: Print every chunk separately
for index, chunk in enumerate(chunks, start=1):
    print("\n" + "=" * 60)
    print(f"Chunk {index}")
    print(f"Chunk length: {len(chunk)} characters")
    print("-" * 60)
    print(chunk)
