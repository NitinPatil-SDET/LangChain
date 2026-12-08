# LangChain Text Splitters — Complete Notes


## 1. Text Splitter kya hota hai?

**Text Splitter** kisi large document ko chhote-chhote parts, yani **chunks**, mein divide karta hai.

Large document ko directly LLM ko dene mein problems ho sakti hain:

- Document model ke context-window limit se bada ho sakta hai.
- Retrieval ke time poora document search karna inefficient hota hai.
- Embedding aur vector-store search ke liye focused chunks zyada useful hote hain.
- Bahut bade chunk mein unrelated information mix ho sakti hai.

Simple flow:

```text
Document Loader
      ↓
Text Splitter
      ↓
Chunks
      ↓
Embedding Model
      ↓
Vector Store
      ↓
Retriever
      ↓
LLM / Chat Model
```

## 2. Important terms

### `chunk_size`

Ek chunk ka target maximum size.

```python
chunk_size=500
```

Actual meaning splitter ke measurement method par depend karta hai:

- Character-based splitter: characters
- Token-based splitter: tokens
- Custom `length_function`: custom measurement

### `chunk_overlap`

Consecutive chunks ke beech repeat hone wala content.

```python
chunk_overlap=50
```

Overlap boundary par context loss ko reduce karta hai. Lekin bahut zyada overlap:

- duplicate embeddings create karta hai,
- vector-store size badhata hai,
- retrieval mein repeated results de sakta hai,
- token cost increase karta hai.

### `separator`

Text ko kis boundary par split karna hai, jaise:

- `"\n\n"` for paragraphs
- `"\n"` for lines
- `" "` for words
- `""` for individual characters

### `split_text()`

Plain string leta hai aur `list[str]` return karta hai.

### `split_documents()`

LangChain `Document` objects leta hai aur chunked `Document` objects return karta hai. Metadata ko preserve karne ke liye RAG pipelines mein yeh zyada useful hai.

### `create_documents()`

One or more strings ko split karke LangChain `Document` objects banata hai.

---

## 3. Installation

Recommended standalone package:

```bash
pip install -U langchain-text-splitters
```

Using `uv`:

```bash
uv add langchain-text-splitters
```

PDF example ke liye:

```bash
pip install -U langchain-community pypdf
```

Semantic chunking example ke liye:

```bash
pip install -U langchain-experimental langchain-openai python-dotenv
```

> **Important:** CampusX repository ke examples older imports use karte hain, jaise `from langchain.text_splitter import ...`. Current LangChain setup mein preferred import `from langchain_text_splitters import ...` hai.

---

## 4. Main splitting strategies

| Strategy | Kaise split karta hai? | Best use case |
|---|---|---|
| Text structure-based | Paragraph → line → word → character hierarchy | General text, articles, reports |
| Length-based | Character ya token limit ke basis par | Strict size/model limits |
| Document structure-based | Markdown headers, HTML tags, JSON objects, code blocks | Structured files |
| Semantic meaning-based | Embedding similarity aur topic change ke basis par | Topic-heavy or mixed-content documents |

---

# 5. Recursive Character Text Splitting

Official LangChain guidance ke according, most generic use cases mein **`RecursiveCharacterTextSplitter` se start karna best hai**.

Yeh default separator order use karta hai:

```python
["\n\n", "\n", " ", ""]
```

Working logic:

1. Pehle paragraph boundary par split karne ki koshish karta hai.
2. Chunk bada ho to line boundary use karta hai.
3. Phir word boundary use karta hai.
4. Last fallback individual characters hota hai.

Is approach ka aim natural text units ko maximum possible extent tak intact rakhna hai.

## Basic example

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """
Space exploration has led to incredible scientific discoveries.
From landing on the Moon to exploring Mars, humanity continues
pushing the boundaries of what is possible beyond Earth.

Space missions have also contributed to satellite communication,
GPS, and medical-imaging technologies.
"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size=120,
    chunk_overlap=20,
    length_function=len,
    is_separator_regex=False,
)

chunks = splitter.split_text(text)

print(f"Total chunks: {len(chunks)}")
for index, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {index}:\n{chunk}")
```

## Parameter explanation

- `chunk_size`: Chunk ka target maximum size.
- `chunk_overlap`: Adjacent chunks ke beech target overlap.
- `length_function=len`: Characters ke basis par size calculate hota hai.
- `is_separator_regex=False`: Separators normal strings hain, regex patterns nahi.

> `chunk_size` ko absolute guarantee na samjhein. Splitter separator boundaries aur document structure ke according practical chunks banata hai.

---

# 6. Character-based / Length-based Splitting

`CharacterTextSplitter` ek configured separator ke basis par text split karta hai aur chunks ko target size ke around combine karta hai.

## CampusX PDF example ka updated version

```python
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter

loader = PyPDFLoader("dl-curriculum.pdf")
documents = loader.load()

splitter = CharacterTextSplitter(
    separator="\n",
    chunk_size=500,
    chunk_overlap=50,
    length_function=len,
)

chunks = splitter.split_documents(documents)

print(f"Pages loaded: {len(documents)}")
print(f"Chunks created: {len(chunks)}")
print(chunks[0].page_content)
print(chunks[0].metadata)
```

### Repository example mein `separator=""` ka meaning

Empty separator character-level splitting ke close hota hai. Yeh fixed-size chunks bana sakta hai, lekin words aur sentences ko unnatural position par tod sakta hai. Normal natural-language documents ke liye recursive splitting generally better starting point hai.

---

# 7. Token-based Splitting

LLM context windows tokens mein measure hote hain. Isliye token-aware splitting model limits ko manage karne mein useful hoti hai.

```python
from langchain_text_splitters import CharacterTextSplitter

text = "LangChain helps developers build applications powered by language models."

splitter = CharacterTextSplitter.from_tiktoken_encoder(
    encoding_name="cl100k_base",
    chunk_size=20,
    chunk_overlap=5,
)

chunks = splitter.split_text(text)
print(chunks)
```

### Character vs token splitting

| Character-based | Token-based |
|---|---|
| Simple aur predictable | Model context ke closer |
| Fast and easy | Tokenizer dependency ho sakti hai |
| Characters count karta hai | Tokens count karta hai |
| Exact model token usage represent nahi karta | Model limit planning ke liye better |

---

# 8. Markdown Splitting

Markdown documents mein headers logical sections define karte hain. Do useful approaches hain.

## Approach A: Language-aware recursive splitting

CampusX repository ka pattern:

```python
from langchain_text_splitters import Language, RecursiveCharacterTextSplitter

markdown_text = """
# Smart Student Tracker

A Python project for managing student records.

## Features

- Add students
- View student details
- Check passing status

## Tech Stack

- Python 3.10+
- No external dependencies
"""

splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.MARKDOWN,
    chunk_size=150,
    chunk_overlap=20,
)

chunks = splitter.split_text(markdown_text)

for index, chunk in enumerate(chunks, start=1):
    print(f"Chunk {index}:\n{chunk}\n")
```

## Approach B: Header-aware splitting with metadata

RAG mein heading context preserve karna ho to `MarkdownHeaderTextSplitter` useful hai.

```python
from langchain_text_splitters import MarkdownHeaderTextSplitter

markdown_text = """
# LangChain

LangChain is a framework for building LLM applications.

## Text Splitters

Text splitters divide documents into chunks.

### Recursive Splitter

This splitter preserves larger text units whenever possible.
"""

headers_to_split_on = [
    ("#", "Header 1"),
    ("##", "Header 2"),
    ("###", "Header 3"),
]

splitter = MarkdownHeaderTextSplitter(
    headers_to_split_on=headers_to_split_on,
    strip_headers=False,
)

chunks = splitter.split_text(markdown_text)

for chunk in chunks:
    print(chunk.page_content)
    print(chunk.metadata)
```

Metadata example:

```python
{
    "Header 1": "LangChain",
    "Header 2": "Text Splitters",
    "Header 3": "Recursive Splitter"
}
```

---

# 9. Python Code Splitting

Code ko plain character limit par split karne se class ya function beech mein cut ho sakta hai. Language-aware splitting code-specific separators ko priority deti hai.

```python
from langchain_text_splitters import Language, RecursiveCharacterTextSplitter

python_code = """
class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def get_details(self):
        return self.name

    def is_passing(self):
        return self.grade >= 6.0

student = Student("Aarav", 20, 8.2)
print(student.get_details())
"""

splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=200,
    chunk_overlap=20,
)

chunks = splitter.split_text(python_code)

for index, chunk in enumerate(chunks, start=1):
    print(f"Chunk {index}:\n{chunk}\n")
```

`Language` enum Markdown aur Python ke alawa multiple languages ke separators support karta hai. Installed version mein available values check karne ke liye:

```python
from langchain_text_splitters import Language

print(list(Language))
```

---

# 10. Semantic Meaning-based Splitting

`SemanticChunker` fixed character boundary ki jagah meaning/topic change detect karne ke liye embeddings use karta hai.

High-level process:

1. Text ko sentences mein divide kiya jata hai.
2. Sentence groups ke embeddings generate hote hain.
3. Adjacent groups ke semantic distance compare hote hain.
4. Large meaning change par breakpoint create hota hai.

```python
from dotenv import load_dotenv
from langchain_experimental.text_splitter import SemanticChunker
from langchain_openai import OpenAIEmbeddings

load_dotenv()

sample_text = """
Farmers were preparing the soil and planting seeds for the next season.
The weather was bright and the fields smelled of fresh grass.

The Indian Premier League is a popular cricket competition.
Fans watch the matches and support their favourite teams.

Cybersecurity protects systems, networks, and data from digital attacks.
Organizations use monitoring, access controls, and incident-response plans.
"""

splitter = SemanticChunker(
    OpenAIEmbeddings(),
    breakpoint_threshold_type="standard_deviation",
    breakpoint_threshold_amount=3,
)

chunks = splitter.create_documents([sample_text])

print(f"Total chunks: {len(chunks)}")
for index, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {index}:\n{chunk.page_content}")
```

## Requirements

`.env` file:

```text
OPENAI_API_KEY=your_real_api_key
```

Do not commit `.env` to GitHub. Add it to `.gitignore`.

## Semantic splitting trade-offs

### Advantages

- Topic boundaries better detect kar sakta hai.
- Mixed-topic documents mein coherent chunks bana sakta hai.
- Retrieval quality improve ho sakti hai.

### Limitations

- Embedding calls ke karan slower hai.
- API usage cost ho sakta hai.
- Threshold tuning required ho sakti hai.
- Short/simple text ke liye unnecessary complexity ho sakti hai.
- `langchain-experimental` APIs version changes ke liye more sensitive ho sakti hain.

---

# 11. Document Structure-based Splitting

Structured documents ko unki natural structure ke according split karna useful hai:

| Document type | Preferred boundary |
|---|---|
| Markdown | Headers such as `#`, `##`, `###` |
| HTML | Tags and sections |
| JSON | Objects and arrays |
| Python/code | Classes, functions, logical blocks |
| PDF | First load pages, then apply a suitable text splitter |

Benefits:

- Logical organization preserve hoti hai.
- Chunk ka internal context stronger hota hai.
- Retrieval aur summarization better ho sakte hain.

---

# 12. `split_text`, `create_documents`, and `split_documents`

## `split_text()`

```python
chunks = splitter.split_text(text)
```

Return type: `list[str]`. Use when only text strings chahiye.

## `create_documents()`

```python
documents = splitter.create_documents(
    [text],
    metadatas=[{"source": "manual.txt"}],
)
```

Return type: `list[Document]`. Use when raw strings ko Document objects banana ho.

## `split_documents()`

```python
chunks = splitter.split_documents(documents)
```

Use when document loader already `Document` objects return kar raha ho. Source/page metadata typically chunks ke saath carry forward hota hai.

---

# 13. Chunk size kaise choose karein?

Universal perfect number nahi hota. Correct value document type, embedding model, query style, and downstream LLM par depend karti hai.

Practical starting experiments:

| Content | Starting `chunk_size` | Starting `chunk_overlap` |
|---|---:|---:|
| Short FAQ / support articles | 300–600 characters | 30–80 |
| General articles / reports | 800–1,500 characters | 100–200 |
| Code | 500–1,200 characters | 50–150 |
| Token-aware RAG | 300–800 tokens | 30–100 tokens |

These are testing ranges, fixed rules nahi.

## Evaluation method

1. Real user questions collect karo.
2. Har strategy se chunks generate karo.
3. Top-k retrieval results inspect karo.
4. Check karo relevant answer-bearing chunk retrieve hua ya nahi.
5. Duplicate/fragmented chunks measure karo.
6. Retrieval quality, latency, and cost compare karo.
7. Chunk size, overlap, and metadata strategy tune karo.

---

# 14. Common mistakes

## Mistake 1: Old imports copy karna

Older repository style:

```python
from langchain.text_splitter import RecursiveCharacterTextSplitter
```

Preferred current style:

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter
```

## Mistake 2: `pip install langchain.text_splitter`

`langchain.text_splitter` Python import path hai, installable package name nahi.

Correct:

```bash
pip install -U langchain-text-splitters
```

## Mistake 3: Overlap always `0` rakhna

Zero overlap valid hai, but boundary context loss ho sakta hai. Retrieval quality compare karke decide karein.

## Mistake 4: Bahut small chunks

- Meaning incomplete ho sakta hai.
- Retrieval fragments return kar sakta hai.
- Vector count aur storage increase hota hai.

## Mistake 5: Bahut large chunks

- Unrelated topics mix ho sakte hain.
- Retrieval less precise hoti hai.
- LLM token usage badhta hai.

## Mistake 6: Metadata ignore karna

RAG chunks mein source filename, page number, section/header, document ID, aur URL jaise metadata preserve karein.

## Mistake 7: Only chunk count dekhkar strategy choose karna

Best splitter woh nahi jo mostly equal chunks banaye. Best splitter woh hai jo real questions ke liye relevant, self-contained context retrieve karwaye.

---

# 15. End-to-end RAG-ready example

```python
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Step 1: Load PDF pages as Document objects
loader = PyPDFLoader("dl-curriculum.pdf")
documents = loader.load()

# Step 2: Configure the recommended generic splitter
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=150,
    length_function=len,
    separators=["\n\n", "\n", ". ", " ", ""],
)

# Step 3: Split while retaining document metadata
chunks = splitter.split_documents(documents)

# Step 4: Add a stable chunk number for traceability
for index, chunk in enumerate(chunks):
    chunk.metadata["chunk_id"] = index

# Step 5: Inspect results before creating embeddings
print(f"Pages loaded: {len(documents)}")
print(f"Chunks created: {len(chunks)}")

for chunk in chunks[:3]:
    print("\nMetadata:", chunk.metadata)
    print("Content:", chunk.page_content[:300])
```

Next RAG steps:

```text
Chunked Documents
      ↓
Embedding Model
      ↓
Vector Store: FAISS / Chroma / Pinecone / Azure AI Search
      ↓
Retriever
      ↓
Prompt + Chat Model
      ↓
Grounded Answer
```

---

# 16. Quick decision guide

- **Normal text / PDF / reports:** Start with `RecursiveCharacterTextSplitter`.
- **Strict model token limits:** Use token-aware splitting.
- **Markdown documentation:** Use `MarkdownHeaderTextSplitter`, optionally followed by recursive splitting.
- **Python or other code:** Use `RecursiveCharacterTextSplitter.from_language(...)`.
- **Mixed-topic content:** Test `SemanticChunker` against recursive splitting.
- **RAG pipeline:** Prefer `split_documents()` so metadata survives.

---

# 17. Final summary

- Text splitters large documents ko retrievable chunks mein convert karte hain.
- `RecursiveCharacterTextSplitter` most general use cases ke liye best starting point hai.
- `chunk_size` context amount control karta hai.
- `chunk_overlap` boundaries par context loss reduce karta hai.
- Markdown, HTML, JSON, and code ke liye structure-aware splitting useful hai.
- Semantic splitting topic changes detect kar sakti hai, but embeddings ke karan cost aur latency badh sakte hain.
- Production RAG quality ke liye real queries ke against retrieval evaluation zaroori hai.
- Current package imports use karein: `langchain_text_splitters`.

---

