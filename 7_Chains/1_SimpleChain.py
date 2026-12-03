from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

model = ChatOllama(
    model="qwen3-vl:8b",
    temperature=1
)

prompt =PromptTemplate(
    template="Genarate 5 fact about {topic}",
    input_variable =['topic']
)

parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke({'topic':'Cricket'})
print(result)

#to get visual represntation
chain.get_graph().print_ascii()