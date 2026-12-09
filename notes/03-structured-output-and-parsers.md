# Structured output and output parsers

## Concept

Structured output asks a model for data in a defined shape, such as a TypedDict or Pydantic model. An output parser reads or validates model output, for example converting a response into a string, JSON-like data, or a Pydantic object. A schema describes the expected shape; it does not guarantee that generated information is true.

## Analogy

A schema is a blank form with named fields. Structured output asks the model to fill the form; a parser checks whether the response can be read in the expected shape.

## Relevant code

- `5_StructureOutput/StructureOutput_TypeDict.py`, `struct_op_Pydantic.py`, `struct_op_JSON.py`, and `struct_op_anooted_typeDict.py`.
- `5_StructureOutput/StructureOutput.md` and `student_scema.json`.
- `6_OutputParsers/JSON_OP_Parser.py`, `Pydantic_OP_Parser.py`, `Structure_OP_Parser.py`, `stringOPParser.py`, and `stringOPParser1.py`.
- `6_OutputParsers/Output_Parser_Notes.md`.

## Run it

From the repository root, start Ollama and ensure `qwen3-vl:8b` is available:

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

The `Structure_OP_Parser.py` example imports `langchain_classic`; install the dependency from the root `requirements.txt`.

## Expected output

Depending on the script, output is a Python dictionary, a Pydantic object, parsed JSON-like data, or plain text. The Pydantic example uses a `Person` model with `name`, `age`, and `city`. Model wording and extracted values can vary.

## Common mistakes

- Confusing valid JSON syntax with a schema that has the correct JSON Schema structure.
- Assuming a parser can repair every malformed response.
- Defining an enum that omits a valid class, such as neutral sentiment.
- Forgetting to validate model-generated values that affect real decisions.
- Importing parser classes from packages that are not installed.
- Treating TypedDict type hints as runtime validation.

The repository's `student_scema.json` has plain strings where JSON Schema property definitions should be schema objects; it is a sample file, not a working validation schema as written.

## Practice task

Create a small Pydantic schema with a title, category, and a list of tags. Ask the model to extract those fields from a short paragraph, then handle a validation or parsing failure explicitly.

## Interview questions and answers

**Q: What is the difference between a parser and a schema?**
A: The schema describes the desired data structure; a parser converts and may validate the model response against that structure.

**Q: Does `TypedDict` validate data at runtime?**
A: No. It primarily provides static type information; runtime validation requires a validation mechanism.

**Q: Why use Pydantic?**
A: It defines typed fields and can validate data at runtime, making structured data easier to check and use.
