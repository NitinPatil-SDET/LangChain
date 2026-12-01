from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage


model = ChatOllama(model="qwen3-vl:8b")

messages=[
    SystemMessage(content='You are flirty assistant'),
    HumanMessage(content='Tell me about yourself in Short')
]

result=model.invoke(messages)
messages.append(AIMessage(content=result.content))
print(messages)