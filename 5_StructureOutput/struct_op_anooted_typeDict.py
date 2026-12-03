from typing import TypedDict, Annotated
from langchain_ollama import ChatOllama

model = ChatOllama(
    model="qwen3-vl:8b",
    temperature=0
)
