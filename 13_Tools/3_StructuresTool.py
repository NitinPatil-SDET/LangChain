from langchain.tools import StructuredTool
from pydantic import BaseModel, Field

class MultiplyInput(BaseModel):
    a:int = Field(required=True, description="The first Number")
    b:int = Field(required=True, description="The Second Number")

def multiply_func(a:int, b:int)->int:
    return a*b

multiply_tool=Stru
