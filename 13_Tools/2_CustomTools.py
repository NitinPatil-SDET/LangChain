from langchain_core.tools import tool

#step1 - create a function
def multiply(a,b):
    """Multiply of two number"""
    return a*b

#step2 - add type hints
def multiply(a:int,b:int)-> int:
    """Multiply of two number"""
    return a*b

#step3 - add tool decorator
@tool
def multiply(a:int,b:int)-> int:
    """Multiply of two number"""
    return a*b

result = multiply.invoke({"a":3, "b":4})
print(f"The answers is : ",result)
print(multiply.name)
print(multiply.description)
