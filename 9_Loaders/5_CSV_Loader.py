from langchain_community.document_loaders import CSVLoader
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

model = ChatOllama(
    model="qwen3-vl:8b",
    temperature=0.3
)

path = r"C:\Nitin\LangChain\9_Loaders\Book\Social_Network_Ads.csv"
loader = CSVLoader(file_path=path)

doc = loader.load()
print('=============================================================================')
print(type(doc))
print('=============================================================================')
print(len(doc))
print('=============================================================================')
print(doc[1].page_content)
print('=============================================================================')
print(doc[0].metadata)
