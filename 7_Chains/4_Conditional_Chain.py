from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableBranch, RunnablePassthrough
from langchain_ollama import ChatOllama

# Create the Ollama chat model used for classification and response generation.
model = ChatOllama(model="qwen3-vl:8b", temperature=0)

# This parser converts the model output into a plain string.
parser = StrOutputParser()

# Classifier prompt: the model must return only one of three sentiment labels.
classification_prompt = PromptTemplate(
    template=(
        "Classify the sentiment of the following customer feedback as "
        "positive, negative, or neutral.\n"
        "Reply with only one word: positive, negative, or neutral.\n\n"
        "Feedback: {feedback}"
    ),
    input_variables=["feedback"],
)

# Classification chain converts customer feedback into a sentiment string.
classification_chain = classification_prompt | model | parser

# Prompt used when the customer feedback is positive.
positive_prompt = PromptTemplate(
    template=(
        "Write a short and friendly thank-you response to this positive "
        "customer feedback:\n{feedback}"
    ),
    input_variables=["feedback"],
)

# Prompt used when the customer feedback is negative.
negative_prompt = PromptTemplate(
    template=(
        "Write a short, polite, and empathetic apology response to this "
        "negative customer feedback:\n{feedback}"
    ),
    input_variables=["feedback"],
)

# Prompt used when the customer feedback is neutral or unclear.
neutral_prompt = PromptTemplate(
    template=(
        "Write a short professional response acknowledging this neutral "
        "customer feedback and ask how it can be improved:\n{feedback}"
    ),
    input_variables=["feedback"],
)

# Create separate response chains for each possible sentiment.
positive_chain = positive_prompt | model | parser
negative_chain = negative_prompt | model | parser
neutral_chain = neutral_prompt | model | parser

# RunnableBranch selects a response chain based on the sentiment returned
# by the classification chain.
branch_chain = RunnableBranch(
    (lambda x: x["sentiment"].strip().lower() == "positive", positive_chain),
    (lambda x: x["sentiment"].strip().lower() == "negative", negative_chain),
    neutral_chain,
)

# RunnablePassthrough.assign keeps the original feedback and adds the
# sentiment returned by classification_chain to the same input dictionary.
chain = RunnablePassthrough.assign(sentiment=classification_chain) | branch_chain

# Run the conditional chain with sample customer feedback.
feedback = "The product is excellent and the delivery was very fast."

result = chain.invoke({"feedback": feedback})

# Print the final response selected by the conditional branch.
print(result)

# Print a text representation of the complete chain workflow.
chain.get_graph().print_ascii()
