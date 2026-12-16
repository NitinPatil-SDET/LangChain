# ============================================================
# LANGCHAIN CUSTOM TOOLS
# ============================================================

# Import the tool decorator from LangChain
from langchain_core.tools import tool

# Import datetime for date and time operations
from datetime import datetime

# Import math for mathematical calculations
import math


# ============================================================
# TOOL 1: MULTIPLICATION
# ============================================================

# Step 1: Create a Python function.
# Step 2: Add type hints for input and output.
# Step 3: Add the @tool decorator.
# Step 4: Write a docstring explaining the tool's purpose.

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integer numbers and return the result."""

    return a * b


# Step 5: Execute the tool using invoke()
result = multiply.invoke({"a": 3, "b": 4})

print("\n========== MULTIPLICATION TOOL ==========")
print("Result:", result)


# ============================================================
# TOOL 2: ADDITION
# ============================================================

# Purpose:
# Add two integer numbers.

@tool
def add(a: int, b: int) -> int:
    """Add two integer numbers and return their sum."""

    return a + b


# Execute addition tool
result = add.invoke({"a": 10, "b": 20})

print("\n========== ADDITION TOOL ==========")
print("Result:", result)


# ============================================================
# TOOL 3: SUBTRACTION
# ============================================================

# Purpose:
# Subtract the second number from the first number.

@tool
def subtract(a: int, b: int) -> int:
    """Subtract integer b from integer a."""

    return a - b


# Execute subtraction tool
result = subtract.invoke({"a": 50, "b": 20})

print("\n========== SUBTRACTION TOOL ==========")
print("Result:", result)


# ============================================================
# TOOL 4: DIVISION
# ============================================================

# Purpose:
# Divide two numbers.
# Handle division by zero.

@tool
def divide(a: float, b: float) -> float:
    """Divide number a by number b. The divisor must not be zero."""

    # Check if divisor is zero
    if b == 0:
        raise ValueError("Cannot divide by zero.")

    return a / b


# Execute division tool
result = divide.invoke({"a": 100, "b": 5})

print("\n========== DIVISION TOOL ==========")
print("Result:", result)


# ============================================================
# TOOL 5: SQUARE ROOT
# ============================================================

# Purpose:
# Calculate the square root of a number.

@tool
def square_root(number: float) -> float:
    """Calculate the square root of a non-negative number."""

    # Negative numbers are not supported by math.sqrt()
    if number < 0:
        raise ValueError("Number must be non-negative.")

    return math.sqrt(number)


# Execute square root tool
result = square_root.invoke({"number": 64})

print("\n========== SQUARE ROOT TOOL ==========")
print("Result:", result)


# ============================================================
# TOOL 6: TEXT LENGTH
# ============================================================

# Purpose:
# Count the total number of characters in a string.

@tool
def count_characters(text: str) -> int:
    """Count the total number of characters in the given text."""

    return len(text)


# Execute character counting tool
result = count_characters.invoke({
    "text": "Learning LangChain Custom Tools"
})

print("\n========== CHARACTER COUNT TOOL ==========")
print("Result:", result)


# ============================================================
# TOOL 7: WORD COUNT
# ============================================================

# Purpose:
# Count words in a sentence.

@tool
def count_words(text: str) -> int:
    """Count the number of whitespace-separated words in text."""

    # Split text into individual words
    words = text.split()

    # Return total number of words
    return len(words)


# Execute word count tool
result = count_words.invoke({
    "text": "LangChain helps developers build AI applications"
})

print("\n========== WORD COUNT TOOL ==========")
print("Result:", result)


# ============================================================
# TOOL 8: TEXT CONVERSION
# ============================================================

# Purpose:
# Convert text into uppercase.

@tool
def convert_uppercase(text: str) -> str:
    """Convert the provided text into uppercase letters."""

    return text.upper()


# Execute uppercase tool
result = convert_uppercase.invoke({
    "text": "hello nitin welcome to langchain"
})

print("\n========== UPPERCASE TOOL ==========")
print("Result:", result)


# ============================================================
# TOOL 9: CURRENT DATE AND TIME
# ============================================================

# Purpose:
# Retrieve the current local date and time.

@tool
def get_current_datetime() -> str:
    """Return the current local system date and time."""

    # Get current system date and time
    current_time = datetime.now()

    # Convert datetime into readable format
    return current_time.strftime("%Y-%m-%d %H:%M:%S")


# Execute datetime tool
# No input arguments are required.
result = get_current_datetime.invoke({})

print("\n========== DATE TIME TOOL ==========")
print("Result:", result)


# ============================================================
# TOOL 10: SIMPLE INTEREST CALCULATOR
# ============================================================

# Purpose:
# Calculate simple interest using:
#
# Simple Interest = (Principal * Rate * Time) / 100

@tool
def calculate_simple_interest(
    principal: float,
    rate: float,
    time: float
) -> float:
    """Calculate simple interest using principal, annual rate percentage, and time in years."""

    # Calculate simple interest
    interest = (principal * rate * time) / 100

    return interest


# Execute simple interest tool
result = calculate_simple_interest.invoke({
    "principal": 10000,
    "rate": 8,
    "time": 2
})

print("\n========== SIMPLE INTEREST TOOL ==========")
print("Result:", result)


# ============================================================
# STORE ALL CUSTOM TOOLS
# ============================================================

# Store custom tools inside a Python list.
# This list can later be passed to a LangChain agent.

tools = [
    multiply,
    add,
    subtract,
    divide,
    square_root,
    count_characters,
    count_words,
    convert_uppercase,
    get_current_datetime,
    calculate_simple_interest
]


# ============================================================
# DISPLAY TOOL INFORMATION
# ============================================================

# Iterate through all custom tools.
for custom_tool in tools:

    print("\n========================================")

    # Display tool name
    print("Tool Name:", custom_tool.name)

    # Display tool description
    print("Description:", custom_tool.description)

    # Display expected input arguments
    print("Arguments:", custom_tool.args)

    print("========================================")
