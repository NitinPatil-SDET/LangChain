# Output Parser

## Definition

**Output Parser ka kaam hai LLM ke response ko ek specific format mein convert karna.**

---

## Types of Output Parsers

### 1. String Output Parser
**LLM → String**

**Example:**

Input:
```text
What is AI?
```

Output:
```text
Artificial Intelligence is the simulation of human intelligence by machines.
```

---

### 2. JsonOutputParser
**LLM → JSON**

**Example:**

Input:
```text
Nitin is 29 years old.
```

Output:
```json
{
  "name": "Nitin",
  "age": 29
}
```

---

### 3. PydanticOutputParser
**LLM → Pydantic Object**

**Example:**

Input:
```text
Nitin is 29 years old.
```

Output:
```python
Person(name='Nitin', age=29)
```

---

## Memory Trick

```text
LLM
 ↓
Raw Text
 ↓
Output Parser
 ↓
Structured Output
```
