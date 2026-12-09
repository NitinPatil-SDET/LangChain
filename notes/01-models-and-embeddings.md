# Models and embeddings

## Concept

An LLM accepts text and generates text. A chat model works with role-based conversation messages. An embedding model turns text into a list of numbers that can be compared or stored for later search; an embedding is not itself a written answer.

## Analogy

An LLM is like a writer responding to a question. An embedding is like a set of coordinates that helps a filing system place similar pieces of text near one another.

## Relevant code

- `1_LLM/1_LLM_Demo.py` — a local `OllamaLLM` prompt.
- `2_ChatModel/1_LocalChatModel.py` and `2_LocalModel.py` — local chat model calls and generation options.
- `2_ChatModel/3_GeminiChatModel.py` — a Gemini chat call that loads environment variables.
- `3_EmbeddingModel/1_EmbeddingModel.py` — creates an Ollama embedding.
- `8_Runnable/TestGoogleModel.py` — checks for `GOOGLE_API_KEY` and calls Gemini.

## Run it

From the repository root, activate the virtual environment and make sure Ollama is running. Pull the model used by the script before invoking a local example:

```powershell
ollama pull qwen3:latest
python .\1_LLM\1_LLM_Demo.py

ollama pull gemma3:latest
python .\2_ChatModel\1_LocalChatModel.py

ollama pull qwen3-vl:8b
python .\2_ChatModel\2_LocalModel.py

ollama pull nomic-embed-text
python .\3_EmbeddingModel\1_EmbeddingModel.py
```

For either Gemini script, copy `.env.example` to `.env`, set `GOOGLE_API_KEY` locally, then run `python .\2_ChatModel\3_GeminiChatModel.py` or `python .\8_Runnable\TestGoogleModel.py`. Verify the model ID in the source is currently available to your API account.

## Expected output

The local text and chat examples print generated text. The embedding example prints the vector's dimension and its first values. Gemini prints the returned message content. Exact text, embedding dimensions, and provider availability depend on the selected model.

## Common mistakes

- Starting a script before starting Ollama or pulling its exact model tag.
- Treating an embedding vector as human-readable output.
- Assuming temperature zero guarantees factual correctness.
- Publishing a real API key or copying `.env` into Git.
- Assuming the Gemini model name in an old example is still available.

## Practice task

Change the prompt in the LLM example, then run the embedding example with two related sentences and two unrelated sentences. Print vector lengths and explore a similarity measure in a separate learner experiment.

## Interview questions and answers

**Q: How is a chat model different from a plain LLM interface?**
A: A chat model is designed around role-based messages; a plain LLM interface commonly accepts a text prompt. Both can generate text.

**Q: What does an embedding represent?**
A: A numeric representation of text useful for similarity and retrieval workflows. It is not a guaranteed summary or a direct answer.

**Q: Does the model remember an earlier `invoke` call?**
A: Usually not. An application must store and resend the relevant conversation messages.
