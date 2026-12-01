from langchain_ollama import ChatOllama


model = ChatOllama(model="qwen3-vl:8b")

chat_history = []
while True:
    user_input=input('you: ')
    chat_history.append(user_input)
    if user_input == 'exit':
        break
    result = model.invoke(chat_history)
    chat_history.append(result.content)
    print('AI :', result.content)

print(chat_history)


