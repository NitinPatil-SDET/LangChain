from langchain_ollama import ChatOllama

chat = ChatOllama(
    model="gemma3:latest",
    temperature=2
)

response = chat.invoke(
    "Give me 2 unique AI project ideas for an Automation Engineer."
)

print(response.content)