from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

model = ChatOllama(
    model="qwen3-vl:8b",
    temperature=1
)

parser = StrOutputParser()

prompt1 =PromptTemplate(
    template="Genarate 100 words report on {topic}",
    input_variable =['topic']
)

prompt2 =PromptTemplate(
    template="Genarate 2 pointer summary from the following text \n {text}",
    input_variable =['text']
)




chain = prompt1 | model | parser | prompt2 | model | parser

result = chain.invoke({'topic':'Cricket'})
print(result)
