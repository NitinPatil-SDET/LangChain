from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_ollama import ChatOllama


model = ChatOllama(model="qwen3-vl:8b")

#n LangChain, a message placeholder is used when you want to insert a list of messages dynamically into a chat prompt, most commonly for chat history.

#chat template
chat_template = ChatPromptTemplate.from_messages([
    ('system','you are a helpful customer support agent'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','{query}')
])


chat_history =[]
#load chat history
path = r'4_Promts\chat_history.txt'
with open(path) as f:
    chat_history.extend(f.readline())

print(chat_history)

#create promt
prompt = chat_template.invoke({'chat_history':chat_history, 'query':'where is my refund'})

print(prompt)