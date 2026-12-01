from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama


model = ChatOllama(
    model="qwen3-vl:8b",
    temperature=0.3,
    num_predict=512,
    reasoning=False,
)



prompt_template = PromptTemplate.from_template(
    """
    You are an experienced Python trainer.

    Explain in one line  following topic: {topic}

    Requirements:
    - Use simple language    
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


print("Calling Ollama...", flush=True)
response = model.invoke(formatted_prompt)
print("Model response:", repr(response.content), flush=True)
print(response.content)