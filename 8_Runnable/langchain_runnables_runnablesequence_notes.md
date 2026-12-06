# LangChain Runnables & `RunnableSequence` Notes


---

## 1. Overview of LangChain Runnables

In `langchain-core`, a **`Runnable`** is the fundamental unit of work. It provides a standard interface that allows components (prompts, LLMs, output parsers, retrievers, custom functions) to be easily invoked, batched, streamed, transformed, and composed into complex pipelines (chains).

### Core Methods of a `Runnable`
Every `Runnable` implements a standard set of synchronous and asynchronous methods:
* **`invoke` / `ainvoke`**: Transforms a single input into a single output.
* **`batch` / `abatch`**: Efficiently processes a list of inputs in parallel.
* **`stream` / `astream`**: Streams back chunks of the output as they are generated.

---

## 2. Key Classes in `langchain_core.runnables`

| Class | Description |
| :--- | :--- |
| **`Runnable`** | The base class representing a unit of work that can be invoked, batched, streamed, transformed, and composed. |
| **`RunnableSequence`** | Executes a sequence of `Runnable` objects where the **output of one becomes the input of the next**. This is the most important composition operator in LangChain. |
| **`RunnableParallel`** | Runs a mapping (dictionary) of `Runnable` objects in parallel and returns a dictionary of their outputs. Alongside `RunnableSequence`, it is one of the two primary composition primitives. |
| **`RunnableLambda`** | Converts a standard Python callable (function/lambda) into a `Runnable`, making it usable in both sync and async chains. |
| **`RunnableBinding`** | Wraps a `Runnable` with additional functionality (like a decorator) while preserving batching, streaming, and async capabilities (e.g., binding stop sequences or tools to an LLM). |
| **`RunnableGenerator`** | A `Runnable` that runs a Python generator function, useful for implementing custom streaming transformations. |
| **`RunnableSerializable`** | A `Runnable` that can be serialized to JSON. |
| **`RunnableConfig`** | A `TypedDict` (with `total=False`) used to pass runtime configuration (callbacks, tags, metadata, concurrency limits) into a `Runnable`. Partial configs can be merged via `merge_configs`. |

---

## 3. Code Walkthrough: `runnable_sequence.py`

The GitHub example demonstrates how to chain multiple LLM calls together using `RunnableSequence` to first **generate a joke** and then **explain that joke**.

### Full Source Code
```python
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain.schema.runnable import RunnableSequence

load_dotenv()

prompt1 = PromptTemplate(
    template="Write a joke about {topic}", input_variables=["topic"]
)

model = ChatOpenAI()

parser = StrOutputParser()

prompt2 = PromptTemplate(
    template="Explain the following joke - {text}", input_variables=["text"]
)

chain = RunnableSequence(prompt1, model, parser, prompt2, model, parser)

print(chain.invoke({"topic": "AI"}))
```

### Step-by-Step Breakdown

1. **Environment Setup:**
   * `load_dotenv()` loads environment variables (such as `OPENAI_API_KEY`) from a `.env` file.
2. **Component Initialization:**
   * **`prompt1`**: A `PromptTemplate` expecting a `topic` variable to ask the LLM for a joke.
   * **`model`**: An instance of `ChatOpenAI()`, which serves as the LLM.
   * **`parser`**: A `StrOutputParser()` that extracts the plain string content from the LLM's `AIMessage` response.
   * **`prompt2`**: A second `PromptTemplate` expecting a `text` variable (the generated joke) to ask the LLM for an explanation.
3. **Building the Sequence:**
   * `chain = RunnableSequence(prompt1, model, parser, prompt2, model, parser)`
   * Notice that `model` and `parser` are reused twice within the same sequence.
4. **Execution:**
   * `chain.invoke({'topic': 'AI'})` triggers the entire pipeline from start to finish and prints the final explanation.

---

## 4. Data Flow Diagram

Here is how data transforms at each step of `chain.invoke({'topic': 'AI'})`:

```text
Input: {'topic': 'AI'}
   │
   ▼
[ prompt1 ] ──► "Write a joke about AI" (PromptValue)
   │
   ▼
[ model ]   ──► AIMessage(content="Why did the AI cross the road?...")
   │
   ▼
[ parser ]  ──► "Why did the AI cross the road?..." (str)
   │
   ▼
[ prompt2 ] ──► "Explain the following joke - Why did the AI cross the road?..." (PromptValue)
   │
   ▼
[ model ]   ──► AIMessage(content="This joke plays on...")
   │
   ▼
[ parser ]  ──► "This joke plays on..." (str)
   │
   ▼
Final Output (printed to console)
```

---

## 5. Best Practices & LCEL Shorthand

* **Modern Import Path:** In newer versions of LangChain, it is recommended to import `RunnableSequence` directly from `langchain_core.runnables` instead of `langchain.schema.runnable`:
  ```python
  from langchain_core.runnables import RunnableSequence
  ```
* **LCEL Pipe Operator (`|`):** LangChain Expression Language (LCEL) provides the `|` operator as syntactic sugar for creating a `RunnableSequence`. The chain in the example can be equivalently written as:
  ```python
  chain = prompt1 | model | parser | prompt2 | model | parser
  ```
