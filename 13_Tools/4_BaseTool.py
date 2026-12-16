# ============================================================
# LANGCHAIN BASETOOL EXAMPLE
# ============================================================

# Import BaseTool to create a custom class-based tool
from langchain_core.tools import BaseTool

# Import BaseModel and Field for input validation
from pydantic import BaseModel, Field

# Import Type for defining the Pydantic schema type
from typing import Type


# ============================================================
# STEP 1: DEFINE INPUT SCHEMA USING PYDANTIC
# ============================================================

# BaseModel defines the input structure.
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
# STEP 2: CREATE CUSTOM TOOL USING BASETOOL
# ============================================================

# Inherit BaseTool to create a custom LangChain tool.

class MultiplyTool(BaseTool):

    # Define the tool name
    name: str = "Multiply"

    # Define the tool description
    # This helps the LLM understand when to use this tool.
    description: str = "Multiply two integer numbers"

    # Connect the Pydantic input schema
    args_schema: Type[BaseModel] = MultiplyInput

    # Define the execution logic
    # _run() is called when the tool executes.

    def _run(self, a: int, b: int) -> int:

        # Multiply two numbers
        result = a * b

        # Return multiplication result
        return result


# ============================================================
# STEP 3: INITIALIZE CUSTOM TOOL
# ============================================================

# Create an object of the custom BaseTool class
multiply_tool = MultiplyTool()


# ============================================================
# STEP 4: EXECUTE CUSTOM TOOL
# ============================================================

# invoke() accepts input as a dictionary.
# LangChain validates inputs using MultiplyInput.
# Then it executes the _run() method.

result = multiply_tool.invoke({
    "a": 3,
    "b": 4
})

# Display multiplication result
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


# ============================================================
# STEP 6: DISPLAY INPUT SCHEMA
# ============================================================

# Display the complete JSON schema
print("\n========== INPUT SCHEMA ==========")

print(multiply_tool.args_schema.model_json_schema())
