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