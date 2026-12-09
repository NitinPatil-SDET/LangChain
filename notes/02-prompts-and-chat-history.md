# Prompts and chat history

## Concept

A prompt template separates reusable instructions from variable input. Chat prompts can assign system and human roles. A chat history only affects a new model call when the application sends that history again.

## Analogy

A prompt template is a form with blanks to fill in. Chat messages are labeled notes showing who said what; a message placeholder is an empty space where a conversation transcript can be inserted.

## Relevant code

- `4_Promts/PromptTemplate.py` — formats a prompt with topic and language variables.
- `4_Promts/ChatPromtTemplate.py` — creates a system/human chat prompt.
- `4_Promts/Messages.py` — builds system and human messages.
- `4_Promts/MessagePlaceholder.py` — uses `MessagesPlaceholder`.
- `4_Promts/Chatbot.py` — interactive input loop.
- `4_Promts/chat_history.txt` — sample message-like text.
- `4_Promts/LangChain Chatbot and Chat History notes.md` — longer discussion of conversation state.

## Run it

From the root, with Ollama running and `qwen3-vl:8b` available:

```powershell
python .\4_Promts\PromptTemplate.py
python .\4_Promts\ChatPromtTemplate.py
python .\4_Promts\Messages.py
python .\4_Promts\MessagePlaceholder.py
python .\4_Promts\Chatbot.py
```

The prompt template and message-construction examples still make model calls in some scripts; they therefore need the configured local model, not just Python dependencies.

## Expected output

The template examples print formatted prompt/message objects or model text. The chatbot prints an assistant response for each user turn and exits when the input is `exit`. Responses vary by model. The current history examples have implementation limitations listed below.

## Common mistakes

- Expecting the model to remember separate calls automatically.
- Sending plain strings where chat history should contain role-tagged messages.
- Treating Python-like message representations in a text file as parsed `HumanMessage` and `AIMessage` objects.
- Using `readline()` when the whole file is needed; extending a list with a string adds individual characters.
- Forgetting prompt variables or passing a different key from the template variable.
- Assuming the current chatbot's memory handling is production-ready.

## Practice task

Build a separate small chat loop that stores `HumanMessage` and returned `AIMessage` objects, supports an `exit` command, and prints only the assistant's content. Keep history in memory and label this as a learning implementation.

## Interview questions and answers

**Q: Why use a prompt template?**
A: It makes instructions reusable and allows named input values to be inserted consistently.

**Q: What do system, human, and AI messages represent?**
A: Instructions for the assistant, user input, and prior assistant responses, respectively.

**Q: Why must chat history be sent again?**
A: Model calls are generally stateless; the application supplies context with each request.
