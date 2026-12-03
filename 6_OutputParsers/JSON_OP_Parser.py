from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

model = ChatOllama(
    model="qwen3-vl:8b",
    temperature=1
)

parser = JsonOutputParser()

template = PromptTemplate(
    template="""
    Give me the name of 5 Avengers.

    {format_instructions}
    """,
    input_variables=[],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    }
)


#Method1
prompt = template.format()
result = model.invoke(prompt)
final_result = parser.parse(result.content)
print(final_result)
print(type(final_result))

#Method2 --> Chains
chain = template | model | parser
result = chain.invoke({})
print(result)


