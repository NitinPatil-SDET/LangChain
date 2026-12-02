from typing import TypedDict
from langchain_ollama import ChatOllama

model = ChatOllama(
    model="qwen3-vl:8b",
    temperature=0
)

#Schema
class Review(TypedDict):
    summary : str
    sentiment : str

structured_model = model.with_structured_output(Review)

result = structured_model.invoke(
    """ The hardware is great but the software feel bloated. there are too many pre-installed apps that I can't remove. Also the UI looks outdated compared to other brands. hopping for a software update fix this """
)

print(type(result))
print(result['summary'])
print(result['sentiment'])


