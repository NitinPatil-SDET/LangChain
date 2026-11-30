from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama

model = ChatOllama(
    model="qwen3-vl:8b",
    temperature=0.3
)



prompt_template = PromptTemplate.from_template(
    """
    You are an experienced Python trainer.

    Explain the following topic: {topic}

    Requirements:
    - Use simple language
    - Provide one practical example
    - Explain it in {language}
    """
)

formatted_prompt = prompt_template.format(
    topic="Python functions",
    language="English"
)

print('---------------------------------------')
print(formatted_prompt)
print('---------------------------------------')

response = model.invoke(formatted_prompt)

print(response.content)