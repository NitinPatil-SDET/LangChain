from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    path=r"C:\Nitin\LangChain\9_Loaders\Book",
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

doc = loader.load()
print('=============================================================================')
print(type(doc))
print('=============================================================================')
print(len(doc))
print('=============================================================================')
print(doc[325].page_content)
print('=============================================================================')
print(doc[0].metadata)

for document in doc:
    print(document.metadata)
