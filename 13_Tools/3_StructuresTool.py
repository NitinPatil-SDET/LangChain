# ============================================================
# LANGCHAIN STRUCTURED TOOL EXAMPLE
# ============================================================

# Import StructuredTool to convert a Python function into a tool
from langchain_core.tools import StructuredTool

# Import BaseModel and Field for input validation
from pydantic import BaseModel, Field


# ============================================================
# STEP 1: DEFINE INPUT SCHEMA USING PYDANTIC
# ============================================================

# BaseModel defines the structure of tool inputs.
# Field provides descriptions and validation rules.

class MultiplyInput(BaseModel):

    # First required integer input
    a: int = Field(
        ...,
        description="The first number"
    )

    # Second required integer input
    b: int = Field(
        ...,
        description="The second number"
    )


# ============================================================
# STEP 2: CREATE A NORMAL PYTHON FUNCTION
# ============================================================

# This function contains the actual business logic.
# It accepts two integers and returns their multiplication.

def multiply_func(a: int, b: int) -> int:
    """Multiply two integer numbers."""

    return a * b


# ============================================================
# STEP 3: CONVERT FUNCTION INTO STRUCTURED TOOL
# ============================================================

# StructuredTool.from_function() converts a normal Python
# function into a LangChain tool.

multiply_tool = StructuredTool.from_function(

    # Python function that will execute
    func=multiply_func,

    # Name of the tool
    name="Multiply",

    # Description helps an LLM understand the tool's purpose
    description="Multiply two integer numbers",

    # Pydantic schema for input validation
    args_schema=MultiplyInput
)


# ============================================================
# STEP 4: EXECUTE STRUCTURED TOOL
# ============================================================

# invoke() accepts input as a dictionary.
# Pydantic validates the input against MultiplyInput.

result = multiply_tool.invoke({
    "a": 3,
    "b": 4
})

print("\n========== TOOL RESULT ==========")
print("Result:", result)


# ============================================================
# STEP 5: DISPLAY TOOL INFORMATION
# ============================================================

# Display tool name
print("Tool Name:", multiply_tool.name)

# Display tool description
print("Description:", multiply_tool.description)

# Display expected input arguments
print("Arguments:", multiply_tool.args)
