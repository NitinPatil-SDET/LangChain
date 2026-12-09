# LangChain Learning Playground

A collection of small Python examples for learning LangChain model calls, prompts, output parsing, runnables, document loading, and text splitting. Most model examples use local Ollama models; a few use Google's Gemini API.

This is a learning repository, not a packaged application. Each numbered folder introduces an idea through standalone scripts. The scripts do not all share one configuration, and some need corrections before they can run; see [known issues](#known-limitations) and the [review report](docs/repository-review-report.md).

## What is implemented

The code currently demonstrates:

| Area | What the examples do |
|---|---|
| LLMs and chat models | Send a prompt to Ollama or Gemini; set model generation options. |
| Embeddings | Create and print an embedding vector with Ollama. |
| Prompts and messages | Format text and chat prompts, define roles, and work with a message placeholder. |
| Chatbot | A terminal loop that sends user input to a local chat model. |
| Structured output and parsers | Request TypedDict, Pydantic, or JSON-shaped results, and parse text responses. |
| Chains and runnables | Compose sequential, parallel, lambda, and conditional workflows. |
| Document loaders | Load text, PDF, CSV, directory, and web content into LangChain documents. |
| Text splitting | Split text, PDF pages, Python code, Markdown, and semantic passages into chunks. |

These are examples, not evidence that the repository includes a production chatbot, RAG application, vector database workflow, deployed service, or automated test suite.

## Learning path

1. Start with [LLM and chat models](1_LLM) and [2_ChatModel](2_ChatModel).
2. Learn the difference between text generation and [embeddings](3_EmbeddingModel).
3. Practice [prompts and chat history](4_Promts) using structured messages and templates.
4. Compare [structured output](5_StructureOutput) with [output parsers](6_OutputParsers).
5. Follow the [chain examples](7_Chains), then study the more general [runnables](8_Runnable).
6. Load source material with [document loaders](9_Loaders), then split it with [text splitters](10_TextSplitter).
7. Try the practice tasks in the [topic notes](notes/).

## Repository map

```text
1_LLM/             Basic local text generation
2_ChatModel/       Ollama chat models and a Gemini chat example
3_EmbeddingModel/  Ollama text embeddings
4_Promts/          Prompt templates, messages, chat history, chatbot
5_StructureOutput/ TypedDict, Pydantic, and JSON-schema examples
6_OutputParsers/   String, JSON, Pydantic, and structured parsers
7_Chains/          Simple, sequential, parallel, and conditional chains
8_Runnable/        Runnable sequences, parallelism, lambdas, Gemini examples
9_Loaders/         Text, PDF, directory, web, and CSV loaders; sample inputs
10_TextSplitter/   Length, recursive, code, Markdown, and semantic splitting
notes/             Beginner-friendly topic guides and exercises
docs/              Review report and shareable profile copy
requirements.txt   Python dependencies used by examples
.env.example       Environment variable name used by Gemini examples
```

The folder spelling `4_Promts` and several script spellings are kept as they exist in the source tree. The old misspelled root guide `REDME.MD` has been replaced with this `README.md`.

## Example guide

The table below describes the scripts' current code, not a promise that every script runs unchanged. Provider and file requirements are noted where they matter.

| Script | What it demonstrates |
|---|---|
| `1_LLM/1_LLM_Demo.py` | Sends one text prompt to an Ollama LLM and prints its answer. |
| `2_ChatModel/1_LocalChatModel.py` | Calls an Ollama chat model with generation settings such as temperature and top-k. |
| `2_ChatModel/2_LocalModel.py` | Calls an Ollama chat model with temperature set to zero. |
| `2_ChatModel/3_GeminiChatModel.py` | Loads environment variables and asks Gemini for a response. |
| `3_EmbeddingModel/1_EmbeddingModel.py` | Creates an Ollama embedding and prints its size and first values. |
| `4_Promts/Messages.py` | Creates system and human messages, invokes a chat model, and adds the response message. |
| `4_Promts/PromptTemplate.py` | Formats a prompt from topic and language inputs, then calls Ollama. |
| `4_Promts/ChatPromtTemplate.py` | Builds a role-based prompt using domain and topic values. |
| `4_Promts/MessagePlaceholder.py` | Inserts a message-history placeholder into a chat prompt; its current file-reading logic needs correction. |
| `4_Promts/Chatbot.py` | Runs a terminal question/answer loop; its current history is stored as plain strings. |
| `5_StructureOutput/StructureOutput_TypeDict.py` | Requests a review summary and sentiment using a TypedDict schema. |
| `5_StructureOutput/struct_op_JSON.py` | Requests review fields through a JSON-schema-like object and prints the result. |
| `5_StructureOutput/struct_op_Pydantic.py` | Requests review fields using a Pydantic model. |
| `5_StructureOutput/struct_op_anooted_typeDict.py` | Requests review fields using an annotated TypedDict. |
| `6_OutputParsers/JSON_OP_Parser.py` | Parses a model response into JSON-like data, shown as a direct call and an LCEL chain. |
| `6_OutputParsers/Pydantic_OP_Parser.py` | Parses and validates generated person fields with Pydantic. |
| `6_OutputParsers/Structure_OP_Parser.py` | Parses three generated facts using response schemas. |
| `6_OutputParsers/stringOPParser.py` | Generates a report and summarizes it in a second model call. |
| `6_OutputParsers/stringOPParser1.py` | Chains two prompts, a model, and a string output parser. |
| `7_Chains/1_SimpleChain.py` | Connects a prompt, Ollama model, and string parser; prompt argument spelling currently needs correction. |
| `7_Chains/2_SequentialChain.py` | Generates a report and then summarizes it; prompt argument spelling currently needs correction. |
| `7_Chains/3_ParallelChain.Py` | Generates notes and quiz questions in parallel, then combines them. |
| `7_Chains/4_Conditional_Chain.py` | Shows sentiment-based response routing, but unresolved merge markers currently prevent parsing. |
| `8_Runnable/1_Sequence_Runnable.py` | Uses Gemini in a sequence to write a joke and then explain it. |
| `8_Runnable/2_Parallel_Runnable.py` | Uses Gemini to create tweet and LinkedIn text in parallel. |
| `8_Runnable/3_LAmda_Runnable.py` | Generates an Ollama joke and uses a lambda runnable to count its words. |
| `8_Runnable/TestGoogleModel.py` | Checks for `GOOGLE_API_KEY` and sends a simple Gemini prompt. |
| `9_Loaders/1_TextLoader.py` | Loads a text file and asks Ollama to summarize it. |
| `9_Loaders/2_PDF_Loader.py` | Loads PDF pages and prints page text and metadata. |
| `9_Loaders/3_Directory_Loader.py` | Loads matching PDFs from a directory and prints document metadata. |
| `9_Loaders/4_WebBase_Loader.py` | Loads a web page and asks Ollama a question about its content. |
| `9_Loaders/5_CSV_Loader.py` | Loads CSV rows as documents and prints an example row. |
| `10_TextSplitter/1_LengthBase_Splitter.py` | Splits loaded PDF documents into character-based chunks. |
| `10_TextSplitter/2_RecursiveCharacterTextSplitter.py` | Splits general prose using ordered text separators. |
| `10_TextSplitter/3_PythonCode_Splitter.py` | Splits a Python sample using Python-aware boundaries. |
| `10_TextSplitter/4_MarkDownFile_Splitter.py` | Splits a Markdown sample using Markdown-aware boundaries. |
| `10_TextSplitter/5_SemanticMeaningBased_Spiltter.py` | Uses Ollama embeddings to create semantic chunks. |

## Setup

### Requirements

- Python 3.10 or newer (use a version compatible with the installed LangChain integrations).
- [Ollama](https://ollama.com/) for local-model examples.
- A Google AI API key only for scripts that instantiate `ChatGoogleGenerativeAI`.
- Internet access for Gemini and the web-loader example.

### Windows PowerShell

From the repository root:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, allow it only for the current terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

The repository's `.gitignore` excludes `.env`. For Gemini examples, copy `.env.example` to `.env` and add your own key locally:

```text
GOOGLE_API_KEY=your_google_api_key
```

Never commit `.env` or paste a real key into source code, examples, screenshots, or issue reports. The local Ollama examples do not require a Google key.

### Prepare Ollama

Start Ollama, then download the model names used by the scripts as needed:

```powershell
ollama pull qwen3:latest
ollama pull qwen3-vl:8b
ollama pull gemma3:latest
ollama pull nomic-embed-text
ollama list
```

Model names and availability can change. Use the exact name configured in the script you are running, and check the Ollama library if a pull fails. The `qwen3-vl:8b` name appears in several examples even though those particular prompts are text-only.

## Run the examples

Run commands from the repository root after activating the environment. These are the scripts present in the repository; they are not a guarantee that every script currently executes successfully. See the relevant [topic note](notes/) for prerequisites and known caveats.

### LLMs, chat models, and embeddings

```powershell
python .\1_LLM\1_LLM_Demo.py
python .\2_ChatModel\1_LocalChatModel.py
python .\2_ChatModel\2_LocalModel.py
python .\2_ChatModel\3_GeminiChatModel.py
python .\3_EmbeddingModel\1_EmbeddingModel.py
```

### Prompts and messages

```powershell
python .\4_Promts\Messages.py
python .\4_Promts\PromptTemplate.py
python .\4_Promts\ChatPromtTemplate.py
python .\4_Promts\MessagePlaceholder.py
python .\4_Promts\Chatbot.py
```

### Structured output and parsers

```powershell
python .\5_StructureOutput\StructureOutput_TypeDict.py
python .\5_StructureOutput\struct_op_JSON.py
python .\5_StructureOutput\struct_op_Pydantic.py
python .\5_StructureOutput\struct_op_anooted_typeDict.py
python .\6_OutputParsers\JSON_OP_Parser.py
python .\6_OutputParsers\Pydantic_OP_Parser.py
python .\6_OutputParsers\Structure_OP_Parser.py
python .\6_OutputParsers\stringOPParser.py
python .\6_OutputParsers\stringOPParser1.py
```

### Chains and runnables

```powershell
python .\7_Chains\1_SimpleChain.py
python .\7_Chains\2_SequentialChain.py
python .\7_Chains\3_ParallelChain.Py
python .\7_Chains\4_Conditional_Chain.py
python .\8_Runnable\1_Sequence_Runnable.py
python .\8_Runnable\2_Parallel_Runnable.py
python .\8_Runnable\3_LAmda_Runnable.py
python .\8_Runnable\TestGoogleModel.py
```

### Loaders

```powershell
python .\9_Loaders\1_TextLoader.py
python .\9_Loaders\2_PDF_Loader.py
python .\9_Loaders\3_Directory_Loader.py
python .\9_Loaders\4_WebBase_Loader.py
python .\9_Loaders\5_CSV_Loader.py
```

### Text splitters

```powershell
python .\10_TextSplitter\1_LengthBase_Splitter.py
python .\10_TextSplitter\2_RecursiveCharacterTextSplitter.py
python .\10_TextSplitter\3_PythonCode_Splitter.py
python .\10_TextSplitter\4_MarkDownFile_Splitter.py
python .\10_TextSplitter\5_SemanticMeaningBased_Spiltter.py
```

The Gemini scripts need `GOOGLE_API_KEY`; local model scripts need Ollama and their selected local model. The web loader needs network access. The semantic splitter needs both Ollama and the `nomic-embed-text` embedding model.

## Topic notes

Each note explains the concepts in simple language and includes an analogy, relevant source files, execution guidance, expected output shape, common mistakes, a practice task, and interview questions with answers.

- [Models and embeddings](notes/01-models-and-embeddings.md)
- [Prompts and chat history](notes/02-prompts-and-chat-history.md)
- [Structured output and parsers](notes/03-structured-output-and-parsers.md)
- [Chains and runnables](notes/04-chains-and-runnables.md)
- [Document loaders](notes/05-document-loaders.md)
- [Text splitting](notes/06-text-splitting.md)

## Known limitations

- `7_Chains/4_Conditional_Chain.py` contains unresolved merge-conflict markers and does not parse as Python.
- `7_Chains/1_SimpleChain.py` and `7_Chains/2_SequentialChain.py` use `input_variable` where `PromptTemplate` expects `input_variables`.
- `4_Promts/Chatbot.py` sends plain strings as chat history rather than role-tagged LangChain messages. `MessagePlaceholder.py` reads only one line of the history file and extends a list with that line's characters; the file contents are Python-like message representations, not parsed message objects.
- Several loader scripts contain absolute paths from the original author's Windows machine; they will not work unchanged on other paths or operating systems.
- `langchain.schema.runnable` is an older import path in two runnable scripts. Prefer `langchain_core.runnables` for the relevant classes when updating them.
- Some imports used by examples are absent from the current `requirements.txt`; the manifest is updated to include the directly imported splitter, experimental, and classic packages, but dependency compatibility should still be verified when upgrading LangChain.
- The Gemini model identifiers in the scripts may not be available in every account or at the time you run them. Check current provider model availability; no specific output is guaranteed.
- Some sample scripts rely on fixed indexes, for example `doc[325]`, and can break if file ordering or page counts change.
- There is no test suite or license file in the repository at this time.

Generated model responses are not deterministic, so the expected output in the notes describes its shape rather than exact wording.

## Troubleshooting

| Symptom | What to check |
|---|---|
| `ModuleNotFoundError` | Activate the intended virtual environment and run `python -m pip install -r requirements.txt`. |
| Ollama connection error | Start Ollama and check `ollama list`; confirm the script's model name is downloaded. |
| Model not found | Pull the exact model tag used in the script, or edit the script to a model available locally. |
| Google authentication error | Set `GOOGLE_API_KEY` in a local `.env`; verify the key is active and has access to the selected model. Do not share the key in logs. |
| Google model not found | The model ID may have changed or may not be enabled for your account; use a currently supported ID. |
| File not found | Run from the repository root. Replace hard-coded `C:\Nitin\LangChain` paths with paths relative to the script. |
| `SyntaxError` in conditional-chain file | That file currently contains merge-conflict markers; it needs a deliberate conflict resolution before execution. |
| Output parser validation error | The model may not have followed the requested schema. Check the prompt and schema, and inspect the raw response without logging credentials. |
| Slow first local response | Ollama may be loading model weights into memory; the model's size and available RAM/VRAM affect latency. |
| Web loader fails | Check network access, source-site availability, and TLS certificates. Do not disable certificate verification. |

## Practice and mini-project ideas

- **Beginner:** Change a prompt's topic and language; compare temperature settings; inspect one loaded document's `page_content` and metadata.
- **Intermediate:** Build a review summarizer using a prompt, Pydantic schema, and parser; create a sequential chain that drafts and then shortens a report.
- **Advanced:** Build a document Q&A prototype by loading local documents, splitting them, embedding chunks, and retrieving relevant passages. The complete retrieval/vector-store application is a learner project, not an implemented feature in this repository.
- **Mini-project ideas:** CSV row explainer; PDF page summarizer; feedback sentiment response; history-aware terminal chatbot; Markdown chunk inspector; semantic chunk comparison tool.

Skills demonstrated by the existing examples include Python, LangChain model integrations, prompt construction, message roles, embeddings, Pydantic schemas, parsing, LCEL/runnables, document ingestion, and chunking. These are learning examples and should not be described as production experience without further work.

## Future improvements (not implemented)

- Resolve the merge conflict and repair the incorrect prompt argument names.
- Use portable paths and structured chat messages, with explicit history handling.
- Add focused tests and a reproducible dependency lock or tested version range.
- Record provider model IDs that are currently supported and document how to configure them.
- Add a small end-to-end retrieval example only after implementing its vector store and retrieval steps.
- Add a license and contribution policy once the repository owner chooses appropriate terms.

## Contributing

1. Fork the repository and create a focused branch.
2. Keep examples small and explain any new dependency or provider credential.
3. Never commit `.env`, API keys, tokens, private URLs, or personal data.
4. Test the changed example with a local model or a safe mock where possible, and note provider requirements.
5. Update the relevant topic note and this README if behavior or setup changes.
6. Open a pull request describing the change, tested command, and any limitations.

Please open a GitHub issue for questions or suggested corrections. There is no formal contribution guide or automated test suite yet.

## Author and contact

**Nitin Patil** — LangChain learning examples.

Repository: [NitinPatil-SDET/LangChain](https://github.com/NitinPatil-SDET/LangChain)

Questions and suggestions: open an issue in this repository. No email address or other private contact detail is published here.

## License

No license file is currently present. Please contact the repository owner before reusing or redistributing the code.
