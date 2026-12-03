from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate

model = ChatOllama(
    model="qwen3-vl:8b", 
    temperature=0
)

template1 = PromptTemplate(
    template="""
    Write a report on {topic}
    in maximum 300 words.
    """,
    input_variables=["topic"]
)

template2 = PromptTemplate(
    template="""
    Summarize the following text in 5 lines.

    {text}
    """,
    input_variables=["text"]
)

report = (template1 | model).invoke(
    {'topic': 'black hole'}
)

summary = (template2 | model).invoke(
    {'text': report.content}
)

print(summary.content)