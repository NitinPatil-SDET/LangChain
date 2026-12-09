# Text splitting

## Concept

A text splitter divides large text or loaded documents into smaller chunks. Chunk size controls the target size and overlap repeats some content across adjacent chunks. Recursive splitting tries natural boundaries; language-aware splitting uses separators appropriate to code or Markdown; semantic splitting uses embeddings to find topic changes.

## Analogy

Splitting a document is like cutting a long article into study cards. Good cuts keep related ideas together, and a small overlap is like repeating the last sentence on the next card so the connection is not lost.

## Relevant code

- `10_TextSplitter/1_LengthBase_Splitter.py` — character-based splitting of PDF documents.
- `2_RecursiveCharacterTextSplitter.py` — recursive text splitting.
- `3_PythonCode_Splitter.py` — Python-aware boundaries.
- `4_MarkDownFile_Splitter.py` — Markdown-aware boundaries.
- `5_SemanticMeaningBased_Spiltter.py` — semantic chunking with Ollama embeddings.
- `10_TextSplitter/Text Splitters.md` and `2_RecursiveTextSplit.png` — existing notes and diagram.

## Run it

From the repository root:

```powershell
python .\10_TextSplitter\1_LengthBase_Splitter.py
python .\10_TextSplitter\2_RecursiveCharacterTextSplitter.py
python .\10_TextSplitter\3_PythonCode_Splitter.py
python .\10_TextSplitter\4_MarkDownFile_Splitter.py
ollama pull nomic-embed-text
python .\10_TextSplitter\5_SemanticMeaningBased_Spiltter.py
```

The first example loads a PDF using a relative path from the repository root. The semantic example requires a running Ollama service and the named embedding model. This folder imports `langchain_text_splitters` and `langchain_experimental`.

## Expected output

The scripts print chunk counts and sample or complete chunk text; the PDF example also prints document metadata. Semantic chunk boundaries can vary with embedding behavior and package version. The examples demonstrate splitting only; they do not build a vector store or a full RAG application.

## Common mistakes

- Assuming every chunk will have exactly `chunk_size` characters.
- Using very small chunks that remove context, or huge chunks that mix unrelated topics.
- Setting overlap so high that many chunks repeat the same text.
- Forgetting metadata when splitting loaded `Document` objects.
- Assuming semantic chunking needs no model; it calls an embedding model.
- Expecting code and Markdown to split cleanly with arbitrary character boundaries.

## Practice task

Run the recursive and Python-aware examples with a similar `chunk_size`. Compare whether class and function boundaries remain readable. Then adjust overlap and record the differences in your own notes.

## Interview questions and answers

**Q: Why split documents before retrieval?**
A: Smaller focused chunks can fit model context limits and make it easier to retrieve relevant sections.

**Q: What is overlap for?**
A: It preserves some context across chunk boundaries, at the cost of duplicated text and storage.

**Q: When might semantic splitting help?**
A: When topic boundaries matter and an embedding model can identify shifts in meaning; it adds latency and complexity compared with simple splitting.
