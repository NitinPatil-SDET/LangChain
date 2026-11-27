from langchain_ollama import OllamaLLM

# Create a model instance that sends prompts to the local Ollama server.
llm = OllamaLLM(model="qwen3:latest")

# Ask the model a question and print its response.
prompt = "What is the capital of India?"
result = llm.invoke(prompt)
print(result)