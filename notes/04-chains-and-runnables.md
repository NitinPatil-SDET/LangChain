# Chains and runnables

## Concept

A runnable is a component that accepts input and produces output using a standard interface. LCEL connects components with `|`. A sequence passes output to the next step, parallel runnables calculate independent outputs together, and a branch selects a route based on input.

## Analogy

A chain is an assembly line: each station transforms the item before passing it on. Parallel runnables are separate stations working on the same input; a branch is a switch that sends the item down one selected lane.

## Relevant code

- `7_Chains/1_SimpleChain.py`, `2_SequentialChain.py`, `3_ParallelChain.Py`, and `4_Conditional_Chain.py`.
- `7_Chains/Chains.MD` — existing chain notes.
- `8_Runnable/1_Sequence_Runnable.py`, `2_Parallel_Runnable.py`, `3_LAmda_Runnable.py`, and `TestGoogleModel.py`.
- `8_Runnable/langchain_runnables_runnablesequence_notes.md`.

## Run it

Ollama examples need the configured local model. Runnable sequence/parallel examples and `TestGoogleModel.py` use Gemini and need `GOOGLE_API_KEY`. Run from the root:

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

`4_Conditional_Chain.py` currently fails Python parsing because it contains merge-conflict markers. The first two chain examples also use a misspelled prompt argument (`input_variable` instead of `input_variables`). Resolve these source issues before expecting those commands to work.

## Expected output

The simple and sequential chains print generated text. The parallel chain produces outputs for both branches. The lambda runnable returns a joke and a word count. The conditional chain is intended to select a customer response. Gemini outputs depend on the API model.

## Common mistakes

- Passing the wrong prompt variable name.
- Connecting steps whose output shape does not match the next step's input shape.
- Assuming parallel branches share one output; they return named results.
- Using old imports such as `langchain.schema.runnable`; the core import is `langchain_core.runnables`.
- Running a file that still contains conflict markers.
- Assuming a model-based sentiment classifier always chooses a valid branch label.

## Practice task

Create a small sequence that generates a short explanation and then turns it into three bullet points. Add a parser and inspect the output at each stage. Do not edit the existing conflict-marked example without deciding which implementation to keep.

## Interview questions and answers

**Q: What does the LCEL `|` operator do?**
A: It composes compatible runnable components into a sequence.

**Q: How does sequential execution differ from parallel execution?**
A: In a sequence, each step receives the previous step's output. Parallel branches process the same input independently and return multiple named results.

**Q: What is a conditional runnable useful for?**
A: Choosing a workflow path based on a condition, such as routing feedback by sentiment.
