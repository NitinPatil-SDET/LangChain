from langchain_community.retrievers import WikipediaRetriever


# Initialize the Wikipedia retriever.
# top_k_results=2 returns the two most relevant Wikipedia documents.
# lang="en" searches the English version of Wikipedia.
retriever = WikipediaRetriever(
    top_k_results=2,
    lang="en",
)


# Define the search query.
query = (
    "The geopolitical history of India and Pakistan "
    "from the perspective of China"
)


# Retrieve relevant Wikipedia documents.
docs = retriever.invoke(query)


# Display the retrieved documents.
if docs:
    print(f"Total documents retrieved: {len(docs)}")

    for index, doc in enumerate(docs, start=1):
        print("\n" + "=" * 80)
        print(f"DOCUMENT {index}")
        print("=" * 80)

        print("Title:", doc.metadata.get("title", "Not available"))
        print("Source:", doc.metadata.get("source", "Not available"))
        print("Summary:", doc.metadata.get("summary", "Not available"))
        print("\nContent:")
        print(doc.page_content)
else:
    print("No relevant Wikipedia documents were found.")
