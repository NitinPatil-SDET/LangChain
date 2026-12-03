# Import the Ollama chat model wrapper
from langchain_ollama import ChatOllama

# Import PromptTemplate to create dynamic prompts
from langchain_core.prompts import PromptTemplate

# Import Pydantic classes for structured output validation
from pydantic import BaseModel, Field

# Import parser that converts LLM output into a Pydantic object
from langchain_core.output_parsers import PydanticOutputParser


# ============================================================
# Step 1: Initialize the LLM
# ============================================================
# Temperature = 0 makes output more deterministic and consistent.
model = ChatOllama(
    model="qwen3-vl:8b",
    temperature=0
)


# ============================================================
# Step 2: Define the expected output schema
# ============================================================
# The LLM must return data matching this structure.
class Person(BaseModel):
    # Person's name
    name: str = Field(
        description="Name of the person"
    )

    # Person's age (must be greater than 18)
    age: int = Field(
        gt=18,
        description="Age of the person"
    )

    # Person's city
    city: str = Field(
        description="Name of the city the person belongs to"
    )


# ============================================================
# Step 3: Create a parser
# ============================================================
# This parser:
# 1. Generates formatting instructions for the LLM.
# 2. Validates the response against the Person schema.
# 3. Converts the response into a Person object.
parser = PydanticOutputParser(
    pydantic_object=Person
)


# ============================================================
# Step 4: Create the prompt template
# ============================================================
# parser.get_format_instructions() tells the LLM exactly
# how to format its response so that the parser can read it.
prompt_template = PromptTemplate(
    template="""
Generate the name, age, and city of a fictional {place} person.

{format_instruction}
""",
    input_variables=["place"],
    partial_variables={
        "format_instruction": parser.get_format_instructions()
    }
)


# ============================================================
# Step 5: Create the LangChain pipeline
# ============================================================
# Flow:
# PromptTemplate
#        ↓
#     LLM
#        ↓
# Pydantic Parser
chain = prompt_template | model | parser


# ============================================================
# Step 6: Execute the chain
# ============================================================
# Pass the value for the {place} variable.
result = chain.invoke(
    {"place": "Sri Lankan"}
)


# ============================================================
# Step 7: Print the structured result
# ============================================================
print(result)

# You can also access individual fields:
print(f"Name : {result.name}")
print(f"Age  : {result.age}")
print(f"City : {result.city}")

#Output
# name='Samantha Perera' age=28 city='Kandy'
# Name : Samantha Perera
# Age  : 28
# City : Kandy