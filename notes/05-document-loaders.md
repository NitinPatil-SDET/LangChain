# Document loaders

## Concept

A document loader reads a source and returns LangChain `Document` objects. A document commonly has `page_content` and `metadata`, such as a filename or page number. A loader reads input; it does not automatically create a complete question-answering or retrieval system.

## Analogy

A loader is like a librarian who takes material from different shelves and puts each item into a standard catalog card with its text and source details.

## Relevant code

- `9_Loaders/1_TextLoader.py` — text file and Ollama summary.
- `2_PDF_Loader.py` — PDF pages.
- `3_Directory_Loader.py` — PDF files in a directory.
- `4_WebBase_Loader.py` — web page and Ollama question.
- `5_CSV_Loader.py` — CSV rows.
- `9_Loaders/Loader.md` — existing loader notes.
- Sample inputs are in `9_Loaders/Book/`.

## Run it

Run from the repository root. Start Ollama and have `qwen3-vl:8b` available for scripts that invoke the model. The PDF and CSV examples mainly print loaded documents.

```powershell
python .\9_Loaders\1_TextLoader.py
python .\9_Loaders\2_PDF_Loader.py
python .\9_Loaders\3_Directory_Loader.py
python .\9_Loaders\4_WebBase_Loader.py
python .\9_Loaders\5_CSV_Loader.py
```

The current scripts contain absolute paths from `C:\Nitin\LangChain`; update those paths to match your checkout before running on another machine. The web example also requires internet access.

## Expected output

The text, PDF, directory, and CSV examples print document counts or samples of `page_content` and metadata. The text and web examples also print model-generated text. A PDF loader commonly returns one document per page; a CSV loader commonly returns one per row. Exact counts depend on the input files.

## Common mistakes

- Running scripts with paths from another computer.
- Assuming every file becomes exactly one document; PDFs and CSVs may create many.
- Indexing a fixed document position when loader ordering can change.
- Expecting `load()` to split content into retrieval-sized chunks.
- Running the web loader without network or while the source website is unavailable.
- Disabling TLS checks to work around certificate errors.

## Practice task

Update a copy of one loader script to build its input path relative to `__file__`. Print the first document's metadata, then compare how many documents the PDF and CSV loaders produce.

## Interview questions and answers

**Q: What does a LangChain `Document` contain?**
A: Usually the document text in `page_content` and a metadata dictionary containing source details.

**Q: Why preserve metadata?**
A: It helps identify, filter, cite, or trace content back to its source.

**Q: Does a loader perform retrieval?**
A: No. Loading is ingestion. Splitting, embedding, indexing, and retrieval are separate steps.
