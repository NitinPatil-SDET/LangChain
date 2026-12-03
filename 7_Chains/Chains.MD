# LangChain Chains - Complete Notes

## Repository

**GitHub Repository:** campusx-official/langchain-chains

This repository demonstrates the most important LangChain chain patterns using LCEL (LangChain Expression Language):

1. Simple Chain
2. Sequential Chain
3. Parallel Chain
4. Conditional Chain

These chains help us connect multiple LangChain components together such as:

- PromptTemplate
- LLM
- Output Parser
- RunnableLambda
- RunnableParallel
- RunnableBranch

---

# 1. What is a Chain?

A Chain is a pipeline where the output of one component becomes the input of the next component.

Example:

```text
User Input
    ↓
Prompt Template
    ↓
LLM
    ↓
Output Parser
    ↓
Final Result
```

Using LCEL:

```python
chain = prompt | model | parser
```

The `|` operator connects components together.

---

# 2. Simple Chain

## Definition

A Simple Chain consists of:

- One Prompt
- One LLM
- One Output Parser

Flow:

```text
Input
  ↓
Prompt
  ↓
LLM
  ↓
Parser
  ↓
Output
```

## Example

```python
prompt = PromptTemplate(
    template="Write a short note on {topic}",
    input_variables=["topic"]
)

chain = prompt | model | StrOutputParser()
```

## Execution

```python
chain.invoke({"topic":"cricket"})
```

## Use Cases

- Content Generation
- Email Writing
- Summarization
- Translation
- Question Answering

---

# 3. Sequential Chain

## Definition

A Sequential Chain executes multiple chains one after another.

Output of Chain 1 becomes input of Chain 2.

Flow:

```text
Input
  ↓
Chain 1
  ↓
Output
  ↓
Chain 2
  ↓
Output
  ↓
Chain 3
  ↓
Final Result
```

## Example Scenario

Step 1:
Generate a company name.

Step 2:
Generate a slogan using that company name.

```text
User Input
      ↓
Company Name Generator
      ↓
Generated Company Name
      ↓
Slogan Generator
      ↓
Final Output
```

## Benefits

- Multi-step reasoning
- Better prompt organization
- Reusable workflows

## Real World Example

```text
Resume
  ↓
Extract Skills
  ↓
Create Job Matches
  ↓
Generate Career Advice
```

---

# 4. Parallel Chain

## Definition

A Parallel Chain runs multiple operations simultaneously.

Flow:

```text
                ┌────────Summary────────┐
Input ──────────┼────────Keywords───────┤
                └────────Sentiment──────┘
                           ↓
                    Combined Output
```

## Example

One article can be:

- Summarized
- Analyzed for sentiment
- Keywords extracted

All at the same time.

## Benefits

- Faster Execution
- Independent Tasks
- Efficient Resource Usage

## Real World Example

```text
Customer Review
       ↓
 ┌───────────────┐
 │ Summary       │
 │ Sentiment     │
 │ Key Points    │
 └───────────────┘
       ↓
Combined Report
```

---

# 5. Conditional Chain

## Definition

A Conditional Chain decides which path to execute based on a condition.

Flow:

```text
                 Positive Review
               ↗
Input → Condition
               ↘
                 Negative Review
```

Different inputs trigger different chains.

## Example

Customer Review:

If Positive:

```text
Generate Thank You Response
```

If Negative:

```text
Generate Apology Response
```

## Real World Example

```text
Support Ticket
      ↓
Priority Check
      ↓
 ┌─────────────┬─────────────┐
 │ High        │ Low         │
 │ Priority    │ Priority    │
 └─────────────┴─────────────┘
      ↓               ↓
Escalate        Normal Queue
```

---

# LCEL (LangChain Expression Language)

LCEL is the modern way of building chains.

Example:

```python
chain = prompt | model | parser
```

Instead of:

```python
chain = LLMChain(
    llm=model,
    prompt=prompt
)
```

## Why LCEL?

- Cleaner Syntax
- Better Readability
- Streaming Support
- Async Support
- Parallel Execution
- Easier Debugging

---

# Common Methods

## invoke()

Runs chain one time.

```python
result = chain.invoke(
    {"topic":"AI"}
)
```

---

## batch()

Runs multiple inputs together.

```python
results = chain.batch([
    {"topic":"AI"},
    {"topic":"Python"}
])
```

---

## stream()

Returns output token by token.

```python
for chunk in chain.stream(
    {"topic":"AI"}
):
    print(chunk)
```

---

# Output Parsers

## StrOutputParser

Converts output into plain text.

```python
parser = StrOutputParser()
```

Output:

```text
String
```

---

## JsonOutputParser

Converts output into JSON.

```python
parser = JsonOutputParser()
```

Output:

```json
{
  "name": "Nitin",
  "city": "Mumbai"
}
```

---

## PydanticOutputParser

Validates output using a schema.

```python
class Person(BaseModel):
    name: str
    age: int

parser = PydanticOutputParser(
    pydantic_object=Person
)
```

Output:

```python
Person(
    name="Nitin",
    age=30
)
```

---

# Interview Questions

### What is a Chain?

A pipeline where multiple LangChain components are connected together.

### What does the `|` operator do?

It connects runnables together in LCEL.

### Difference between Sequential and Parallel Chain?

Sequential:
Output of one step becomes input of next step.

Parallel:
Multiple tasks execute simultaneously.

### When should we use Conditional Chains?

When workflow changes based on conditions or business rules.

### Why use LCEL?

- Cleaner code
- Better performance
- Streaming support
- Parallel execution
- Easy maintenance

---

# Quick Revision

## Simple Chain

```text
Prompt → LLM → Parser
```

## Sequential Chain

```text
Chain1 → Chain2 → Chain3
```

## Parallel Chain

```text
Input → Multiple Chains → Combined Result
```

## Conditional Chain

```text
Input → Condition → Different Chains
```

---

# Key Takeaway

LangChain Chains help us build AI workflows by connecting prompts, models, parsers, and custom logic together.

The four most important chain types are:

1. Simple Chain
2. Sequential Chain
3. Parallel Chain
4. Conditional Chain

These form the foundation of almost every advanced LangChain application, including RAG systems, AI agents, chatbots, document processors, and automation workflows.