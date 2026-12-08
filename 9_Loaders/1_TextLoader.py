#Text loader : A simple commanly used loader for loading text files
from langchain_community.document_loaders import TextLoader
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

model = ChatOllama(
    model="qwen3-vl:8b",
    temperature=0.3
)

prompt = PromptTemplate(
    template='Write a summary for the following poem - \n {poem}',
    input_variables=['poem']
)

parser = StrOutputParser()

path = r"C:\Nitin\LangChain\9_Loaders\Book\cricket.txt"
loader = TextLoader(path, encoding="utf8")

docs = loader.load()
print('3*------------------------------*3')
print(type(docs))
print(docs[0].page_content)
print(len(docs))
print(docs[0].metadata)
print('3*------------------------------*3')

chain =prompt | model | parser
print(chain.invoke({'poem':docs[0].page_content}))
