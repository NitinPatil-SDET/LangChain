text(prompt) --> LLM --> Response(Text) : Unstructure output

Text --> LLM -->  JSON/Data formate  : Structure Output
Structure Output can pass to next as Input

Use case:
Data Exctraction --> 
API Building --> 
To build Agents --> 
ToolCalling --> 

structure output is powerfull

LLM 
1. can generate structure output (with_structure_output) | model.with_structured_output(Schema)
2. can't generate structure output (Output_parcer)

TypeDict  : TypedDict is a Python typing construct (introduced in PEP 589) that lets you define dictionaries with a fixed set of string keys and specific value types, enabling static type checking without changing runtime behavior.

e.g :
------------------------------
from typing import TypedDict
class Movie(TypedDict):
    name: str
    year: int
movie: Movie = {"name": "Blade Runner", "year": 1982}
-----------------------------------------



