# ============================================================
# IMPORT REQUIRED LIBRARIES
# ============================================================

# Import decorator for creating custom LangChain tools
from langchain_core.tools import tool

# Import message classes for maintaining conversation history
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage,
    ToolMessage
)

# Import ChatOllama for connecting to the local Ollama model
from langchain_ollama import ChatOllama


# ============================================================
# STEP 1: TOOL CREATION
# ============================================================

# The @tool decorator converts Python functions into
# LangChain tools that can be called by an LLM.
#
# Each tool contains:
# 1. Tool name
# 2. Description (docstring)
# 3. Input parameters
# 4. Execution logic


# ------------------------------------------------------------
# TOOL 1: MULTIPLICATION
# ------------------------------------------------------------

@tool
def multiply(a: float, b: float) -> float:
    """
    Multiply two numbers and return the result.

    Args:
        a (float): First number.
        b (float): Second number.

    Returns:
        float: Multiplication result.
    """

    return a * b


# ------------------------------------------------------------
# TOOL 2: ADDITION
# ------------------------------------------------------------

@tool
def addition(a: float, b: float) -> float:
    """
    Add two numbers and return their sum.

    Args:
        a (float): First number.
        b (float): Second number.

    Returns:
        float: Addition result.
    """

    return a + b


# ------------------------------------------------------------
# TOOL 3: SUBTRACTION
# ------------------------------------------------------------

@tool
def subtraction(a: float, b: float) -> float:
    """
    Subtract the second number from the first number.

    Args:
        a (float): First number.
        b (float): Second number.

    Returns:
        float: Subtraction result.
    """

    return a - b


# ------------------------------------------------------------
# TOOL 4: DIVISION
# ------------------------------------------------------------

@tool
def division(a: float, b: float) -> float:
    """
    Divide the first number by the second number.

    Args:
        a (float): Dividend.
        b (float): Divisor.

    Returns:
        float: Division result.

    Raises:
        ValueError: If the divisor is zero.
    """

    # Prevent division by zero
    if b == 0:
        raise ValueError("Cannot divide by zero.")

    return a / b


# ============================================================
# STEP 2: TOOL CALLING (BIND TOOLS WITH LLM)
# ============================================================

# Initialize the locally running Ollama model
model = ChatOllama(
    model="qwen3-vl:8b",
    temperature=0
)

# Create a list containing all available tools
tools = [
    multiply,
    addition,
    subtraction,
    division
]

# Create a dictionary for executing tools by name
#
# Example:
# tool_map["addition"] returns the addition tool.
#
# This avoids writing separate if/elif conditions
# for every tool.

tool_map = {
    tool.name: tool
    for tool in tools
}

# Bind all four tools to the LLM
#
# IMPORTANT:
# bind_tools() only makes tools available to the LLM.
# It does not execute them.

llm_with_tools = model.bind_tools(tools)


# ============================================================
# STEP 3: INITIALIZE CONVERSATION HISTORY
# ============================================================

# SystemMessage defines the chatbot's behavior.
# HumanMessage stores user questions.
# AIMessage stores model responses and tool calls.
# ToolMessage stores tool execution results.

chat_history = [
    SystemMessage(
        content=(
            "You are a helpful AI assistant. "
            "You have four mathematical tools: "
            "multiply, addition, subtraction, and division. "
            "Use the appropriate tool whenever mathematical "
            "calculations are required. "
            "Use tool results to answer accurately. "
            "Remember the conversation history."
        )
    )
]


# ============================================================
# STEP 4: START INTERACTIVE CMD CHATBOT
# ============================================================

print("\n==========================================")
print("       LANGCHAIN TOOL CALLING CHATBOT")
print("==========================================")
print("Model: qwen3-vl:8b")
print("Available Tools:")
print("1. Multiplication")
print("2. Addition")
print("3. Subtraction")
print("4. Division")
print("------------------------------------------")
print("Commands:")
print("exit    - Stop chatbot")
print("history - View conversation history")
print("clear   - Clear conversation history")
print("==========================================\n")


# Keep the chatbot running until the user exits
while True:

    # --------------------------------------------------------
    # STEP 4.1: GET USER INPUT
    # --------------------------------------------------------

    user_input = input("\nYou: ").strip()

    # Exit chatbot
    if user_input.lower() == "exit":
        print("\nChatbot stopped.")
        break

    # Ignore empty input
    if not user_input:
        print("Please enter a question.")
        continue

    # --------------------------------------------------------
    # STEP 4.2: DISPLAY CONVERSATION HISTORY
    # --------------------------------------------------------

    if user_input.lower() == "history":

        print("\n========== CONVERSATION HISTORY ==========")

        for message in chat_history:

            if isinstance(message, HumanMessage):
                print("You:", message.content)

            elif isinstance(message, ToolMessage):
                print("Tool Result:", message.content)

            elif isinstance(message, AIMessage):

                if message.content:
                    print("AI:", message.content)

                if message.tool_calls:
                    print("AI Tool Calls:", message.tool_calls)

        continue

    # --------------------------------------------------------
    # STEP 4.3: CLEAR CONVERSATION HISTORY
    # --------------------------------------------------------

    if user_input.lower() == "clear":

        # Keep only the SystemMessage
        chat_history = chat_history[:1]

        print("Conversation history cleared.")
        continue

    # --------------------------------------------------------
    # STEP 4.4: ADD USER QUESTION TO HISTORY
    # --------------------------------------------------------

    chat_history.append(
        HumanMessage(content=user_input)
    )

    try:

        # ----------------------------------------------------
        # STEP 4.5: INVOKE LLM
        # ----------------------------------------------------

        # Send the complete conversation history to the LLM.
        # The LLM decides whether a tool is required.

        response = llm_with_tools.invoke(chat_history)

        # Save AI response in conversation history
        chat_history.append(response)

        # ----------------------------------------------------
        # STEP 4.6: CHECK TOOL CALLS
        # ----------------------------------------------------

        # Maximum number of tool-calling rounds
        max_tool_iterations = 5
        iteration = 0

        # Continue while the LLM requests tools
        while response.tool_calls and iteration < max_tool_iterations:

            iteration += 1

            # ------------------------------------------------
            # STEP 4.7: EXECUTE REQUESTED TOOLS
            # ------------------------------------------------

            for tool_call in response.tool_calls:

                # Extract tool information
                tool_name = tool_call["name"]
                tool_args = tool_call["args"]
                tool_call_id = tool_call["id"]

                print("\n========== TOOL CALLING ==========")
                print("Selected Tool:", tool_name)
                print("Arguments:", tool_args)

                # Check whether the requested tool exists
                if tool_name in tool_map:

                    try:

                        # Find the selected tool from the dictionary
                        selected_tool = tool_map[tool_name]

                        # Execute the tool using LLM arguments
                        result = selected_tool.invoke(tool_args)

                        print("\n========== TOOL EXECUTION ==========")
                        print("Result:", result)

                        tool_result = str(result)

                    except Exception as tool_error:

                        # Handle tool execution errors
                        tool_result = (
                            f"Tool execution failed: {tool_error}"
                        )

                        print("Tool Error:", tool_result)

                else:

                    # Handle unknown tool requests
                    tool_result = f"Unknown tool: {tool_name}"

                    print("Tool Error:", tool_result)

                # --------------------------------------------
                # STEP 4.8: SAVE TOOL RESULT IN HISTORY
                # --------------------------------------------

                # ToolMessage connects the execution result
                # with the original LLM tool call.

                chat_history.append(
                    ToolMessage(
                        content=tool_result,
                        tool_call_id=tool_call_id
                    )
                )

            # ------------------------------------------------
            # STEP 4.9: SEND TOOL RESULT BACK TO LLM
            # ------------------------------------------------

            # Send updated conversation history to the LLM.
            # The model can now use the tool result to
            # generate a natural-language response.

            response = llm_with_tools.invoke(chat_history)

            # Save the new AI response
            chat_history.append(response)

        # ----------------------------------------------------
        # STEP 4.10: DISPLAY FINAL ANSWER
        # ----------------------------------------------------

        if response.tool_calls:

            print("\nAI: Tool execution limit reached.")

        else:

            print("\nAI:", response.content)

    except Exception as error:

        print("\nError:", error)

        # Remove the latest user message if processing failed
        # before an AI response was added.
        if chat_history and isinstance(chat_history[-1], HumanMessage):
            chat_history.pop()
