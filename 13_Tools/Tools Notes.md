# LangChain Tools, Custom Tools, and Toolkits: Complete Notes


## Table of Contents

1. [What is a tool?](#1-what-is-a-tool)
2. [Why LLMs need tools](#2-why-llms-need-tools)
3. [How tools fit into an AI agent](#3-how-tools-fit-into-an-ai-agent)
4. [Types of tools](#4-types-of-tools)
5. [Built-in/integration tools](#5-built-inintegration-tools)
6. [Custom tools and when to create them](#6-custom-tools-and-when-to-create-them)
7. [Three ways to create custom tools](#7-three-ways-to-create-custom-tools)
8. [Approach 1: `@tool`](#8-approach-1-tool)
9. [Approach 2: `StructuredTool`](#9-approach-2-structuredtool)
10. [Approach 3: `BaseTool`](#10-approach-3-basetool)
11. [Comparison of all three approaches](#11-comparison-of-all-three-approaches)
12. [Toolkits](#12-toolkits)
13. [Tool metadata, schemas, and invocation](#13-tool-metadata-schemas-and-invocation)
14. [Real-world automation examples](#14-real-world-automation-examples)
15. [Common errors and troubleshooting](#15-common-errors-and-troubleshooting)
16. [Security and production checklist](#16-security-and-production-checklist)
17. [Quick revision and interview questions](#17-quick-revision-and-interview-questions)
18. [References](#18-references)

---

## 1. What is a tool?

**Definition:** A tool is a callable function or API exposed in a structured way so an LLM-powered application can understand what it does, what arguments it accepts, and when to use it.

In simple Hinglish: **LLM sochta hai ki kya karna hai; tool actual kaam karta hai.**

For example:
- LLM interprets: “What is 3 multiplied by 4?”
- Tool performs: `3 * 4`
- Tool returns: `12`
- LLM can explain the result to the user.

A tool usually exposes:
- **Name:** identifier such as `multiply`.
- **Description:** what the tool does, useful for tool selection.
- **Input schema:** expected arguments and types.
- **Execution logic:** Python function, API request, database query, etc.
- **Output:** a result the application/agent can use.

**Important distinction:** A tool does not have to be connected to an LLM. You can call it directly with `.invoke()` for testing. An LLM does not execute the tool merely by mentioning it; an agent/application must perform the tool call.

## 2. Why LLMs need tools

The first screenshot contrasts LLM capabilities with actions requiring external systems.

| LLMs can do well | Why tools are useful |
|---|---|
| Reason about instructions | Fetch current weather, news, or live data |
| Generate natural-language responses | Perform reliable calculations |
| Suggest a plan or code | Call external APIs |
| Analyze supplied text | Execute approved code or commands |
| Explain database concepts | Query an actual database |

A model can sometimes calculate or answer from its existing knowledge, but **tools provide external data and deterministic execution**. Tools do not automatically guarantee accuracy; results still need validation.

### Example: live news

Without a search tool, an LLM may not know today's headlines. With a search integration, the application can retrieve current results and provide them to the model.

### Example: enterprise RPA

A model can interpret “Check the status of workflow ABC,” while a custom tool can call an approved AutomationEdge/API endpoint and return a structured status. The agent must be granted permission and the tool must enforce access controls.

## 3. How tools fit into an AI agent

The second screenshot describes an agent as an LLM-powered system that can decide and take actions using tools/APIs to achieve a goal.

**Conceptual flow:**

```text
User request
    |
    v
Agent / orchestration loop
    |
    +--> LLM: understand request and select an action
    |
    +--> Tool: perform approved external action
    |        |
    |        v
    |    Tool result
    |        |
    +<-------+
    |
    v
LLM: interpret result and respond (or request another tool)
    |
    v
Final answer
```

**Roles:**
- **LLM:** language understanding, reasoning, selecting a tool, composing a response.
- **Tool:** execution or retrieval.
- **Agent runtime:** routes calls, handles results, manages iteration and stopping conditions.

**Caution:** An agent is not automatically autonomous or safe. Its capabilities depend on the tools exposed, permissions, and runtime controls.

## 4. Types of tools

The screenshots divide tools into two broad categories:

```text
Tools
├── Built-in / integration tools
│   └── Pre-existing implementations you install and configure
└── Custom tools
    └── Your own Python logic, APIs, or business workflows
```

| Type | Meaning | Example |
|---|---|---|
| Built-in/integration | Existing tool implementation supplied by LangChain packages or integrations | DuckDuckGo search, Wikipedia search |
| Custom | Tool you define for your application | Multiply, validate transaction, check RPA status |

“Built-in” in lecture notes means **prebuilt integrations**, not necessarily part of the Python standard library or `langchain` base package. Many require separate packages, API keys, configuration, or network access. “Production-ready with no setup” is **not universally true**.

## 5. Built-in/integration tools

### 5.1 Examples from the screenshots

| Tool or integration name shown | Intended use | Important qualification |
|---|---|---|
| `DuckDuckGoSearchRun` | Web search | Requires search dependency and internet |
| `WikipediaQueryRun` | Wikipedia summaries | Requires wrapper and `wikipedia` package |
| `PythonREPLTool` | Run Python code | Found in `langchain-experimental`; dangerous with untrusted code |
| `ShellTool` | Run shell commands | Dangerous with untrusted commands |
| `RequestsGetTool` | HTTP GET requests | Must restrict destinations; avoid SSRF |
| `GmailSendMessageTool` | Send Gmail messages | Integration, credentials, scopes and availability vary |
| `SlackSendMessageTool` | Post Slack messages | Integration, token and permissions required |
| `SQLDatabaseQueryTool` | Execute SQL | Use restricted read-only access where possible |

These are **illustrative names from the screenshots**. Exact imports, package locations, and availability can change across LangChain versions. Do not assume every named tool imports from `langchain_community.tools`.

### 5.2 Install for the examples below

```powershell
python -m pip install -U langchain-core langchain-community langchain-experimental wikipedia arxiv duckduckgo-search
```

Search integrations may change dependencies or service behavior. If the search provider fails, check the installed version and integration documentation.

### 5.3 DuckDuckGo and ShellTool

```python
from langchain_community.tools import DuckDuckGoSearchRun, ShellTool

# Web search: internet access required
search_tool = DuckDuckGoSearchRun()
print(search_tool.invoke("Top news in India today"))

# Windows command; use only trusted, fixed commands
shell_tool = ShellTool()
print(shell_tool.invoke("dir"))
# Linux/macOS equivalent: shell_tool.invoke("ls")
```

**Correction from our earlier example:** `shell_tool.invoke(ls)` is invalid unless `ls` is an existing Python variable. Pass the command as a string: `"ls"` or `"dir"`.

### 5.4 Wikipedia and Arxiv

```python
from langchain_community.tools import WikipediaQueryRun, ArxivQueryRun
from langchain_community.utilities import WikipediaAPIWrapper, ArxivAPIWrapper

# Configure how many entries and how much text to return
wiki_api = WikipediaAPIWrapper(top_k_results=2, doc_content_chars_max=1000)
wiki_tool = WikipediaQueryRun(api_wrapper=wiki_api)
print(wiki_tool.invoke("Artificial Intelligence"))

arxiv_api = ArxivAPIWrapper(top_k_results=2, doc_content_chars_max=1500)
arxiv_tool = ArxivQueryRun(api_wrapper=arxiv_api)
print(arxiv_tool.invoke("Retrieval Augmented Generation"))
```

### 5.5 Python REPL

```python
from langchain_experimental.tools import PythonREPLTool

# ONLY run trusted code. Never expose unrestricted execution to untrusted users.
python_tool = PythonREPLTool()
print(python_tool.invoke("print(10 + 20)"))
```

### 5.6 Other useful integrations

- **HTTP/API tools:** read information from approved API endpoints; validate URLs and responses.
- **SQL tools:** inspect or query a restricted database account; never give arbitrary write access by default.
- **Email/Slack tools:** actions with external side effects; require authentication and explicit authorization.
- **File tools:** read/list approved directories; restrict filesystem paths.

**Production recommendation:** start with a custom narrow tool wrapping one approved endpoint or SQL query rather than giving an agent generic shell, Python, network, or database access.

## 6. Custom tools and when to create them

The fourth screenshot defines custom tools as tools you create yourself. Use them when:

1. You want to call **your own API**.
2. You need to encapsulate **business logic**.
3. You want an LLM to interact with **your database, product, or app**.

Examples for an automation engineer:
- `validate_loan_account()` checks a LAN against approved rules.
- `get_rpa_job_status()` queries an automation platform API.
- `check_transaction_amount()` enforces limits.
- `find_report_file()` lists approved files in a report directory.

The screenshot's hand-drawn API/application connection represents the idea of exposing an application function to an agent through a tool interface.

## 7. Three ways to create custom tools

The fifth screenshot shows:

1. **`@tool` decorator:** easiest for ordinary functions.
2. **`StructuredTool` with Pydantic:** wrap an existing function with an explicit input schema.
3. **`BaseTool` subclass:** define a class-based tool with custom execution logic.

The screenshot correctly describes `BaseTool` as the underlying abstract interface and `StructuredTool` as a structured tool type. **Nuance:** `@tool` can also generate structured schemas and accept a custom Pydantic `args_schema`; structured inputs are not exclusive to `StructuredTool`.

## 8. Approach 1: `@tool`

### 8.1 Learning progression

**Step 1: ordinary function**

```python
def multiply(a, b):
    """Multiply two numbers."""
    return a * b
```

**Step 2: add type hints**

```python
def multiply(a: int, b: int) -> int:
    """Multiply two integers."""
    return a * b
```

Type hints describe expected types; ordinary Python functions do not automatically validate them at runtime.

**Step 3: add the decorator**

```python
from langchain_core.tools import tool

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integer numbers and return the product."""
    return a * b

# LangChain tool inputs are passed as a dictionary
result = multiply.invoke({"a": 3, "b": 4})
print("Answer:", result)  # 12

# Metadata is attached to the TOOL object
print("Name:", multiply.name)
print("Description:", multiply.description)
print("Arguments:", multiply.args)
```

### 8.2 More custom tools

```python
from langchain_core.tools import tool
from datetime import datetime

@tool
def add(a: int, b: int) -> int:
    """Return the sum of two integers."""
    return a + b

@tool
def divide(a: float, b: float) -> float:
    """Divide a by nonzero b."""
    if b == 0:
        raise ValueError("Division by zero is not allowed")
    return a / b

@tool
def count_words(text: str) -> int:
    """Count whitespace-separated words in text."""
    return len(text.split())

@tool
def uppercase(text: str) -> str:
    """Convert text to uppercase."""
    return text.upper()

@tool
def current_local_time() -> str:
    """Return the current local system time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print(add.invoke({"a": 10, "b": 20}))
print(divide.invoke({"a": 100, "b": 5}))
print(count_words.invoke({"text": "Learning LangChain tools"}))
print(uppercase.invoke({"text": "hello"}))
print(current_local_time.invoke({}))  # No arguments
```

**Note:** `datetime.now()` returns the machine's local time, not a guaranteed timezone. For a specific timezone, use timezone-aware datetime logic.

## 9. Approach 2: `StructuredTool`

A `StructuredTool` wraps a normal Python function. A Pydantic model explicitly defines the input fields and validation.

```python
# ============================================================
# STRUCTURED TOOL: MULTIPLICATION
# ============================================================
from langchain_core.tools import StructuredTool
from pydantic import BaseModel, Field

# Step 1: Define required inputs and descriptions
class MultiplyInput(BaseModel):
    a: int = Field(..., description="The first number")
    b: int = Field(..., description="The second number")

# Step 2: Define normal Python business logic
def multiply_func(a: int, b: int) -> int:
    """Multiply two integer numbers."""
    return a * b

# Step 3: Wrap the function as a tool
multiply_tool = StructuredTool.from_function(
    func=multiply_func,
    name="Multiply",
    description="Multiply two integer numbers",
    args_schema=MultiplyInput,
)

# Step 4: Invoke with a dictionary
result = multiply_tool.invoke({"a": 3, "b": 4})
print("Result:", result)  # 12

# Step 5: Inspect TOOL metadata
print(multiply_tool.name)
print(multiply_tool.description)
print(multiply_tool.args)
print(multiply_tool.args_schema.model_json_schema())
```

### Why `Field(...)`?

- `...` means **required**.
- `description=` tells the agent/application what the argument means.
- Pydantic can add constraints, e.g. `Field(..., gt=0)` for a strictly positive number.
- `Field(required=True)` is not the recommended way to make a field required in Pydantic v2.

**Correction:** `multiply_func.name` fails because `multiply_func` is an ordinary function. The tool metadata belongs to `multiply_tool.name`.

### StructuredTool example: simple interest with validation

```python
from langchain_core.tools import StructuredTool
from pydantic import BaseModel, Field

class InterestInput(BaseModel):
    principal: float = Field(..., gt=0, description="Principal amount, greater than zero")
    annual_rate: float = Field(..., ge=0, description="Annual interest rate in percent")
    years: float = Field(..., ge=0, description="Duration in years")

def simple_interest(principal: float, annual_rate: float, years: float) -> float:
    """Calculate simple interest; no compounding."""
    return principal * annual_rate * years / 100

interest_tool = StructuredTool.from_function(
    func=simple_interest,
    name="SimpleInterest",
    description="Calculate simple interest for a principal, annual rate, and years",
    args_schema=InterestInput,
)

print(interest_tool.invoke({"principal": 10000, "annual_rate": 8, "years": 2}))
# 1600.0
```

## 10. Approach 3: `BaseTool`

`BaseTool` is the abstract base class/interface for LangChain tools. Subclass it when you need more control over execution, state, or integration details.

```python
# ============================================================
# BASETOOL: MULTIPLICATION
# ============================================================
from typing import Type
from langchain_core.tools import BaseTool
from pydantic import BaseModel, Field

# Step 1: Define validated inputs
class MultiplyInput(BaseModel):
    a: int = Field(..., description="The first number")
    b: int = Field(..., description="The second number")

# Step 2: Define a class-based tool
class MultiplyTool(BaseTool):
    # Annotated class fields required by Pydantic-based BaseTool
    name: str = "Multiply"
    description: str = "Multiply two integer numbers"
    args_schema: Type[BaseModel] = MultiplyInput

    # Step 3: Implement the synchronous execution method
    def _run(self, a: int, b: int) -> int:
        """Execute the multiplication."""
        return a * b

# Step 4: Create an instance
multiply_tool = MultiplyTool()

# Step 5: Invoke through the public API
print("Result:", multiply_tool.invoke({"a": 3, "b": 4}))
print("Name:", multiply_tool.name)
print("Description:", multiply_tool.description)
print("Arguments:", multiply_tool.args)
```

**Important details:**
- Override `_run()` for synchronous execution.
- Override `_arun()` if you need a custom native asynchronous implementation; do not assume synchronous code is automatically non-blocking.
- Call `.invoke()` (or `.ainvoke()` for async use) from application code instead of calling `_run()` directly.
- Class attributes such as `name`, `description`, and `args_schema` need type annotations.

## 11. Comparison of all three approaches

| Aspect | `@tool` | `StructuredTool.from_function()` | `BaseTool` subclass |
|---|---|---|---|
| Main pattern | Decorate function | Wrap function | Inherit class |
| Amount of code | Low | Medium | Higher |
| Multiple inputs | Yes | Yes | Yes |
| Pydantic input schema | Inferred or explicit | Inferred or explicit | Explicit or configured |
| Execution code | Decorated function | Wrapped function | `_run()` method |
| Best fit | Small functions | Existing business functions, explicit schemas | Stateful/custom execution and lifecycle |
| Typical choice | Start here | Choose for schema clarity | Choose when subclassing adds value |

**Rule of thumb:** Use the simplest approach that meets the requirement. Do not subclass `BaseTool` just to multiply two numbers.

## 12. Toolkits

The sixth screenshot defines a **toolkit** as a bundle of related tools serving a common purpose. It gives a Google Drive example: create, search, and read file operations.

```text
Google Drive toolkit (conceptual example)
├── Create file tool
├── Search file tool
└── Read file tool
```

The screenshot labels the example tools `GoogleDriveCreateFileTool`, `GoogleDriveSearchTool`, and `GoogleDriveReadFileTool`. Treat those names as **illustrative**, not verified current importable classes. Real integration packages and APIs may use different names.

### Tool vs toolkit vs agent

| Concept | What it is | Example |
|---|---|---|
| Tool | One callable capability | `search_file` |
| Toolkit | Collection of related tools | Search, read, create files |
| Agent | LLM plus orchestration that can choose tools | Decides to search and then read |

### Build a simple toolkit-like collection yourself

```python
from langchain_core.tools import tool

@tool
def search_report(report_name: str) -> str:
    """Search for a report by name in an approved index (demo)."""
    return f"Demo search for: {report_name}"

@tool
def read_report(report_id: str) -> str:
    """Read a report by ID from an approved source (demo)."""
    return f"Demo contents for: {report_id}"

# A list groups related tools for later agent configuration.
# This is a toolkit-like bundle, not a BaseToolkit subclass.
report_tools = [search_report, read_report]
for t in report_tools:
    print(t.name, t.description)
```

**Why toolkits help:** reusable groupings, clearer permissions, easier maintenance, and domain-based organization. A toolkit does **not** automatically grant API credentials or enforce access controls.

## 13. Tool metadata, schemas, and invocation

```python
from langchain_core.tools import tool

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integers."""
    return a * b

print(multiply.name)         # Tool name
print(multiply.description)  # Tool description
print(multiply.args)         # Argument schema (dict)
print(multiply.invoke({"a": 3, "b": 4}))  # Execute: 12
```

### What is a schema?

A schema specifies the expected **names**, **types**, **required fields**, and optional **constraints/descriptions** of inputs. It helps the runtime validate arguments and helps tool-calling models format requests correctly.

### Direct invocation vs agent invocation

- **Direct:** Developer explicitly calls `multiply.invoke({...})`.
- **Agent:** Model selects a tool and proposes arguments; the application executes the tool and returns the result to the model.

**Crucial:** Tool calling is a protocol/application behavior, not proof that the model itself executed Python code.

## 14. Real-world automation examples

### 14.1 Transaction validation tool

```python
from langchain_core.tools import tool

@tool
def validate_transaction(amount: float, currency: str) -> str:
    """Validate a positive INR transaction amount against a demo limit of 100000."""
    if currency.upper() != "INR":
        return "Rejected: only INR is supported"
    if amount <= 0:
        return "Rejected: amount must be positive"
    if amount > 100000:
        return "Rejected: amount exceeds demo limit"
    return "Valid: transaction meets demo rules"

print(validate_transaction.invoke({"amount": 25000, "currency": "INR"}))
```

**Demo assumption:** The INR 100,000 limit is an example only, **not a bank policy**. Real business rules must come from your approved requirements.

### 14.2 Safe report status tool (no external API required)

```python
from langchain_core.tools import tool

@tool
def get_job_status(job_id: str) -> str:
    """Return a demo automation job status from an in-memory mapping."""
    demo_jobs = {"JOB-101": "Completed", "JOB-102": "Running"}
    return demo_jobs.get(job_id, "Not found")

print(get_job_status.invoke({"job_id": "JOB-101"}))
```

This is **synthetic demo data**. For production, replace the in-memory mapping with an authenticated, read-only AutomationEdge or other approved API call. Validate IDs, enforce authorization, set timeouts, and handle errors.

### 14.3 Choosing tools for an AI/RPA project

| User request | Recommended narrow tool |
|---|---|
| “Check job 123 status” | `get_job_status(job_id)` |
| “Validate this LAN” | `validate_loan_account(lan)` |
| “Find yesterday's report” | `find_report(date, report_type)` |
| “Calculate simple interest” | `simple_interest(principal, rate, years)` |
| “Create a Jira issue” | `create_jira_issue(project_key, summary, description)` with explicit permission/confirmation |

For a workflow with side effects, such as ticket creation, payment, file deletion, or sending a message, require a separate authorization/confirmation boundary before execution.

## 15. Common errors and troubleshooting

| Problem | Cause | Fix |
|---|---|---|
| `NameError: name 'ls' is not defined` | Command passed as variable | Use `"ls"` or `"dir"` |
| `AttributeError: 'function' object has no attribute 'name'` | Metadata read from ordinary function | Use `multiply_tool.name` |
| Missing field validation error | Required schema input omitted | Pass all required dictionary keys |
| Tool import error | Version/package moved or missing | Check package version and official reference |
| Wikipedia/Arxiv request fails | Network or dependency issue | Install integration dependencies; check connectivity |
| Shell/Python tool security issue | Arbitrary code/command execution | Remove unrestricted tool; expose narrow approved operations |
| Division by zero | Invalid business input | Validate `b != 0` |
| Agent chooses wrong tool | Ambiguous tool names/descriptions | Write precise names, descriptions, and argument fields |

### Example: invalid Pydantic input

```python
from pydantic import BaseModel, Field, ValidationError

class MultiplyInput(BaseModel):
    a: int = Field(..., description="First integer")
    b: int = Field(..., description="Second integer")

try:
    MultiplyInput(a=3)  # Missing b
except ValidationError as exc:
    print(exc)
```

## 16. Security and production checklist

- **Least privilege:** Restrict API tokens, filesystem paths, database roles, and scopes.
- **Validate inputs:** Pydantic schemas, allowed values, limits, and business rules.
- **Avoid arbitrary execution:** Do not expose unrestricted `ShellTool` or `PythonREPLTool` to untrusted users.
- **Guard external requests:** Allowlist domains, prevent SSRF, set timeouts and size limits.
- **Separate read and write:** Prefer read-only tools by default; confirm consequential writes.
- **Handle failures:** Catch network errors, retries, rate limits, and unexpected response shapes.
- **Keep secrets out of prompts/logs:** Use environment variables or a secret manager.
- **Log safely:** Record tool name, request ID, duration, outcome, and sanitized errors.
- **Do not trust tool output blindly:** Treat external text as untrusted data, not instructions.
- **Test independently:** Call `.invoke()` with valid, invalid, missing, and boundary inputs before agent integration.

## 17. Quick revision and interview questions

### One-minute summary

- **Tool:** callable function/API exposed with name, description, schema, and execution behavior.
- **Built-in/integration tool:** pre-existing tool you install/configure.
- **Custom tool:** your own application-specific function.
- **`@tool`:** quickest way to convert a function into a LangChain tool.
- **`StructuredTool`:** function wrapper with structured input schema.
- **`BaseTool`:** class-based abstract foundation for custom tools.
- **Toolkit:** collection of related tools.
- **Agent:** LLM-driven orchestration that chooses tools and handles results.
- **`.invoke()`**: direct tool execution method.

### Interview Q&A

**Q1. Can a tool be called without an LLM?**
Yes. Use `.invoke()` directly.

**Q2. Does `@tool` only support one argument?**
No. It supports multiple structured arguments.

**Q3. Is `StructuredTool` required for Pydantic validation?**
No. `@tool` also supports structured schemas; `StructuredTool` makes wrapping an existing function explicit.

**Q4. What is `_run()`?**
The synchronous execution method implemented by a `BaseTool` subclass.

**Q5. Why is a docstring important?**
It describes the tool's behavior and helps a model choose it appropriately.

**Q6. How is a toolkit different from a tool?**
A toolkit groups related tools; each tool performs a particular operation.

**Q7. Is every prebuilt tool production-ready without setup?**
No. Many require credentials, dependencies, permissions, and safety controls.

**Q8. What is the biggest risk of generic shell or Python tools?**
Untrusted inputs can trigger arbitrary command or code execution.

### Practice tasks

1. Add a `percentage()` tool using `@tool`.
2. Create a `LoanInput` Pydantic model with positive principal and nonnegative rate.
3. Wrap a loan calculation with `StructuredTool.from_function()`.
4. Implement the same calculation as a `BaseTool` subclass.
5. Group three read-only report tools into a toolkit-like list.
6. Test missing arguments, zero values, and invalid types.

## 18. References


### Official documentation (verify exact imports against your installed version)

- [LangChain tools guide](https://docs.langchain.com/oss/python/langchain/tools)
- [LangChain Core tools API reference](https://reference.langchain.com/python/langchain-core/tools)
- [LangChain Community tools/integrations reference](https://reference.langchain.com/python/langchain-community/agent_toolkits/load_tools)
- [Pydantic fields documentation](https://docs.pydantic.dev/latest/concepts/fields/)

---


