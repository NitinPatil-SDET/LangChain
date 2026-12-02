# LangChain with Ollama: Local AI Learning Playground

[![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-0.3+-green)](https://python.langchain.com/)
[![Ollama](https://img.shields.io/badge/Ollama-Local%20LLMs-black)](https://ollama.com/)
[![License](https://img.shields.io/badge/Status-Learning%20Project-orange)](#license)

> A hands-on workspace for learning how to build local AI applications with **LangChain**, **Ollama**, chat prompts, embeddings, and structured outputs.

---

## Table of Contents

- [What You Can Learn](#what-you-can-learn)
- [Project Structure](#project-structure)
- [Learning Roadmap](#learning-roadmap)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configure Ollama](#configure-ollama)
- [Run the Examples](#run-the-examples)
- [Code Examples](#code-examples)
- [Helpful Commands](#helpful-commands)
- [Troubleshooting](#troubleshooting)
- [Learning Notes](#learning-notes)
- [License](#license)

---

## What You Can Learn

This repository is organized as a progressive LangChain journey:

| Skill | Demonstrated by |
|---|---|
| Call a local LLM | [`1_LLM_Demo.py`](./1_LLM/1_LLM_Demo.py) |
| Configure a chat model | [`1_LocalChatModel.py`](./2_ChatModel/1_LocalChatModel.py) |
| Tune model behavior | [`2_LocalModel.py`](./2_ChatModel/2_LocalModel.py) |
| Generate text embeddings | [`1_EmbeddingModel.py`](./3_EmbeddingModel/1_EmbeddingModel.py) |
| Build reusable prompt templates | [`PromptTemplate.py`](./4_Promts/PromptTemplate.py) |
| Structure chat conversations | [`ChatPromtTemplate.py`](./4_Promts/ChatPromtTemplate.py) |
| Add chat history dynamically | [`MessagePlaceholder.py`](./4_Promts/MessagePlaceholder.py) |
| Create an interactive chatbot | [`Chatbot.py`](./4_Promts/Chatbot.py) |
| Generate typed structured output | [`StructureOutput_TypeDict.py`](./5_StructureOutput/StructureOutput_TypeDict.py) |

---

## Project Structure

```text
LangChain/
├── 1_LLM/
│   └── 1_LLM_Demo.py                 # Basic Ollama text generation
├── 2_ChatModel/
│   ├── 1_LocalChatModel.py           # Local chat model with generation parameters
│   └── 2_LocalModel.py               # Deterministic chat response example
├── 3_EmbeddingModel/
│   └── 1_EmbeddingModel.py           # Create a vector embedding
├── 4_Promts/
│   ├── Messages.py                   # System, human, and AI messages
│   ├── PromptTemplate.py             # Reusable text prompt
│   ├── ChatPromtTemplate.py          # System and human chat roles
│   ├── MessagePlaceholder.py         # Dynamic chat-history insertion
│   ├── Chatbot.py                    # Interactive terminal chatbot
│   ├── chat_history.txt              # Example conversation history
│   └── LangChain Chatbot and Chat History notes.md
├── 5_StructureOutput/
│   ├── StructureOutput_TypeDict.py   # TypedDict structured response
│   └── StructureOutput.md            # Structured-output concepts
├── requirements.txt                  # Python dependencies
└── REDME.MD                          # This project guide
```

> The folder name `4_Promts` and `ChatPromtTemplate.py` are retained to match the existing repository.

---

## Learning Roadmap

Move through the folders in this order:

1. **Text generation**
   - Learn how `OllamaLLM` receives a prompt and returns text.
2. **Chat models**
   - Learn chat-specific calls and response controls.
3. **Generation settings**
   - Experiment with temperature, sampling, token limits, and repeat penalties.
4. **Embeddings**
   - Convert text into numeric vectors for search and similarity applications.
5. **Prompt templates**
   - Separate user input from prompt instructions.
6. **Conversation history**
   - Send structured messages to preserve context.
7. **Interactive chatbot**
   - Build a terminal conversation loop.
8. **Structured output**
   - Ask a model to return typed dictionary-shaped data.

---

## Prerequisites

- Windows 10 or Windows 11
- Python 3.10 or newer
- Ollama installed and running
- A local model downloaded for each example

---

## Installation

### 1. Clone the Repository

```powershell
git clone https://github.com/NitinPatil-SDET/LangChain.git
cd LangChain
```

### 2. Create a Virtual Environment

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## Configure Ollama

Start the Ollama application or verify that the Ollama service is running.

Download the models used in the examples:

```powershell
ollama pull qwen3:latest
ollama pull qwen3-vl:8b
ollama pull gemma3:latest
ollama pull nomic-embed-text
```

List downloaded models:

```powershell
ollama list
```

Test Ollama directly:

```powershell
ollama run qwen3:latest "What is LangChain?"
```

---

## Run the Examples

Run these commands from the repository root.

### Basic LLM

```powershell
python .\1_LLM\1_LLM_Demo.py
```

### Chat Model

```powershell
python ".\2_ChatModel\1_LocalChatModel.py"
python ".\2_ChatModel\2_LocalModel.py"
```

### Embeddings

```powershell
python ".\3_EmbeddingModel\1_EmbeddingModel.py"
```

### Prompt Examples

```powershell
python ".\4_Promts\Messages.py"
python ".\4_Promts\PromptTemplate.py"
python ".\4_Promts\ChatPromtTemplate.py"
python ".\4_Promts\MessagePlaceholder.py"
```

### Interactive Chatbot

```powershell
python ".\4_Promts\Chatbot.py"
```

Type `exit` to stop the chatbot.

### Structured Output

```powershell
python ".\5_StructureOutput\StructureOutput_TypeDict.py"
```

---

## Code Examples

### Basic Local LLM

```python
from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="qwen3:latest")
answer = llm.invoke("What is the capital of India?")

print(answer)
```

### Local Chat Model

```python
from langchain_ollama import ChatOllama

chat = ChatOllama(
    model="gemma3:latest",
    temperature=0.3,
)

response = chat.invoke("Suggest three LangChain project ideas.")
print(response.content)
```

### Reusable Prompt Template

```python
from langchain_core.prompts import PromptTemplate

prompt = PromptTemplate.from_template(
    "Explain {topic} in simple {language}."
)

formatted_prompt = prompt.format(
    topic="Python functions",
    language="English",
)
```

### Text Embedding

```python
from langchain_ollama import OllamaEmbeddings

embeddings = OllamaEmbeddings(model="nomic-embed-text")
vector = embeddings.embed_query("Hello world")

print(len(vector))
```

### Structured Output

```python
from typing import TypedDict


class Review(TypedDict):
    summary: str
    sentiment: str
```

Pass `Review` to `model.with_structured_output(Review)` when you need dictionary-shaped model output.

---

## Generation Parameters

| Parameter | Purpose | Typical use |
|---|---|---|
| `temperature` | Controls randomness | Lower for factual answers; higher for creative output |
| `max_tokens` / `num_predict` | Limits generated output | Set a predictable response size |
| `top_p` | Limits vocabulary by cumulative probability | Lower values produce more focused answers |
| `top_k` | Limits sampling to the top K words | Small values reduce unpredictability |
| `repeat_penalty` | Discourages repeated text | Increase to reduce repetition |

Start with a low temperature for technical questions and increase it only when creativity is needed.

---

## Helpful Commands

### Ollama

```powershell
ollama --version
ollama list
ollama ps
ollama pull <model-name>
ollama run <model-name>
```

### Python Environment

```powershell
python --version
python -m pip freeze
deactivate
```

### Git

```powershell
git status
git --no-pager log -5 --oneline
```

---

## Troubleshooting

### Ollama is not running

1. Start Ollama from the Windows Start menu.
2. Run `ollama list`.
3. Retry the Python script.

### Model not found

Download the model referenced in the script:

```powershell
ollama pull qwen3:latest
ollama pull qwen3-vl:8b
ollama pull gemma3:latest
ollama pull nomic-embed-text
```

### Module not found

Make sure the virtual environment is active, then reinstall dependencies:

```powershell
pip install -r requirements.txt
```

### Slow first response

The first request may take longer while Ollama loads the model into memory. Subsequent requests are usually faster.

### Chat script cannot remember context

A model call is normally stateless. Store `SystemMessage`, `HumanMessage`, and `AIMessage` objects and send the relevant history with every request.

For long conversations, keep recent messages, summarize older messages, or retrieve relevant history instead of retaining every message forever.

---

## Learning Notes

Detailed reference material is available in:

- [`LangChain Chatbot and Chat History notes.md`](./4_Promts/LangChain%20Chatbot%20and%20Chat%20History%20notes.md)
- [`StructureOutput.md`](./5_StructureOutput/StructureOutput.md)

### Core Concepts

- **LLM:** Generates text from a string prompt.
- **Chat model:** Works with role-based messages.
- **Prompt template:** Creates reusable prompts with variables.
- **Message placeholder:** Inserts dynamic message lists into a prompt.
- **Embedding:** Represents text as a numeric vector.
- **Chat history:** Stores previous messages and sends relevant context back to the model.
- **Structured output:** Converts model results into predictable schemas.

---

## License

This repository is intended for personal learning and experimentation. Add a license before distributing or using the project in production.
