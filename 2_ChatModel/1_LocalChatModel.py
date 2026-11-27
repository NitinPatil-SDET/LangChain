from langchain_ollama import ChatOllama


chat = ChatOllama(
    model="gemma3:latest",
    temperature=2.0,
    max_tokens=100,
    top_p=0.9,
    top_k=40,
    repeat_penalty=1.1,
)

response = chat.invoke(
    "Give me 2 unique AI project ideas for an Automation Engineer."
)

print(response.content)

# Parameter reference:
# | Parameter       | Meaning                                             |
# |-----------------|-----------------------------------------------------|
# | temperature     | Creativity level. 0 = serious, 2 = crazy/random     |
# | max_tokens      | Maximum words/tokens model can generate             |
# | top_p           | Limits vocabulary choices. Lower = focused answers  |
# | top_k           | Chooses from top K probable words                   |
# | repeat_penalty  | Prevents repeating the same text again and again    |

