# LangChain Document Loader Notes

This folder demonstrates loading text, PDF, directory, web, and CSV sources with LangChain. A loader's `load()` method returns a list of `Document` objects. Each document has `page_content` and `metadata`; a file or page can produce one or more documents depending on the loader.

## Examples

| Script | Loader | Input | Typical result |
| --- | --- | --- | --- |
| [1_TextLoader.py](./1_TextLoader.py) | `TextLoader` | [cricket.txt](./Book/cricket.txt) | One document containing the text file. Prints its content and metadata, then asks Ollama to summarize it. |
| [2_PDF_Loader.py](./2_PDF_Loader.py) | `PyPDFLoader` | [dl-curriculum.pdf](./Book/dl-curriculum.pdf) | One document per PDF page. This sample has 23 pages. Prints the first page and its metadata. |
| [3_Directory_Loader.py](./3_Directory_Loader.py) | `DirectoryLoader` with `PyPDFLoader` | PDF files directly inside `Book` | Loads each matching PDF and returns page documents. The two PDFs here have 326 and 23 pages, for 349 pages total if both load successfully. |
| [4_WebBase_Loader.py](./4_WebBase_Loader.py) | `WebBaseLoader` | GeeksforGeeks Python article | Fetches the page and creates a document from its content; then asks Ollama a question about it. |
| [5_CSV_Loader.py](./5_CSV_Loader.py) | `CSVLoader` | [Social_Network_Ads.csv](./Book/Social_Network_Ads.csv) | One document per data row. This sample has 400 rows and columns for user ID, gender, age, estimated salary, and purchase outcome. |

The other PDF in `Book`, `Building Machine Learning Systems with Python - Second Edition.pdf`, is also picked up by the directory example.

## Running the examples

From the repository root, activate the virtual environment and run a script:

```powershell
.\venv\Scripts\Activate.ps1
python .\9_Loaders\1_TextLoader.py
```

Install the project's dependencies from the repository root if needed:

```powershell
python -m pip install -r requirements.txt
```

The text and web examples invoke `ChatOllama` with `qwen3-vl:8b`. Ollama must be running and that model must be available locally for those examples to complete. The PDF and CSV examples print loaded documents; their current ChatOllama setup is not used to answer a prompt.

## Practical notes

- `PyPDFLoader` normally creates one `Document` per page. Page metadata helps locate a page in the source PDF.
- `DirectoryLoader` uses `glob='*.pdf'`, so it matches PDFs in the specified directory, not arbitrary nested folders.
- Avoid relying on a fixed position such as `doc[325]` in the directory output. File ordering can change; use document metadata to find the source and page you want.
- The scripts use absolute paths rooted at `C:\Nitin\LangChain`. For reuse elsewhere, build paths relative to the script directory, for example with `pathlib.Path(__file__).parent`.
- `load()` reads all matched content into memory. For large directories, consider a lazy-loading workflow and process documents incrementally.
- The web example needs network access. Set a descriptive `USER_AGENT` environment variable to identify requests. On Windows, `pip-system-certs` lets Requests use the system certificate store; do not turn off TLS certificate verification to work around certificate errors.
- The `langchain-community` deprecation notice is separate from loading errors. It indicates that the integration package may change; consult current LangChain migration guidance before changing the import.

## Dependency pointers

The repository's root `requirements.txt` contains the LangChain integrations used here, plus `pypdf`, `beautifulsoup4`, and `pip-system-certs`. `beautifulsoup4` is required by `WebBaseLoader` for HTML parsing. `pip-system-certs` is relevant to HTTPS requests when the Windows system certificate store is needed.
