from langchain_community.document_loaders import WebBaseLoader
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

model = ChatOllama(
    model="qwen3-vl:8b",
    temperature=0.3
)


loader = WebBaseLoader(
    web_path="https://www.geeksforgeeks.org/python-programming-language/"
)

prompt = PromptTemplate(
    template='Answer the following question \n {question} from the following text - \n {text}',
    input_variables=['question','text']
)


parser = StrOutputParser()

docs = loader.load()
print('=============================================================================')
print(type(docs))
print(len(docs))
print('=============================================================================')
print(docs[0].page_content)


chain = prompt | model | parser


print('=============================================================================')
print(chain.invoke({'question':'What is the product that we are talking about?', 'text':docs[0].page_content}))
