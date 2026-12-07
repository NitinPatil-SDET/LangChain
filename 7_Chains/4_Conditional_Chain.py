<<<<<<< HEAD
from pydantic import BaseModel, Field

from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda, RunnableBranch


# =====================================================
# LLM
# =====================================================

model = ChatOllama(
    model="qwen3-vl:8b",
    temperature=0
)

parser = StrOutputParser()


# =====================================================
# Schema
# =====================================================

class Sentiment(BaseModel):
    sentiment: str = Field(
        description="positive or negative"
    )


structured_model = model.with_structured_output(Sentiment)


# =====================================================
# Classifier Prompt
# =====================================================

classifier_prompt = PromptTemplate(
    template="""
Classify the sentiment of the following feedback.

Feedback:
{feedback}

Return:
positive or negative
""",
    input_variables=["feedback"]
)


# =====================================================
# Classification Function
# =====================================================

def classify_feedback(input_data):

    result = (
        classifier_prompt
        | structured_model
    ).invoke(
        {"feedback": input_data["feedback"]}
    )

    return {
        "feedback": input_data["feedback"],
        "sentiment": result.sentiment
    }


classifier_chain = RunnableLambda(classify_feedback)


# =====================================================
# Positive Prompt
# =====================================================

positive_prompt = PromptTemplate(
    template="""
Write a thank-you response.

Feedback:
{feedback}
""",
    input_variables=["feedback"]
)


positive_chain = (
    positive_prompt
    | model
    | parser
)


# =====================================================
# Negative Prompt
# =====================================================

negative_prompt = PromptTemplate(
    template="""
Write an apology response.

Feedback:
{feedback}
""",
    input_variables=["feedback"]
)


negative_chain = (
    negative_prompt
    | model
    | parser
)


# =====================================================
# Branch
# =====================================================

branch_chain = RunnableBranch(

    (
        lambda x: x["sentiment"].lower() == "positive",
        positive_chain
    ),

    (
        lambda x: x["sentiment"].lower() == "negative",
        negative_chain
    ),

    RunnableLambda(
        lambda x: "Unable to determine sentiment."
    )
)


# =====================================================
# Final Chain
# =====================================================

chain = classifier_chain | branch_chain


# =====================================================
# Execute
# =====================================================

result = chain.invoke(
    {
        "feedback": "This is a beautiful phone"
    }
)

print(result)
=======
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
>>>>>>> 9bd4154eb8530cc420ffa97fef20ed7f6e34ebf3
