# ============================================================
# LANGCHAIN BUILT-IN TOOLS
# ============================================================

# Import required tools
from langchain_community.tools import (
    DuckDuckGoSearchRun,
    ShellTool,
    WikipediaQueryRun,
    ArxivQueryRun,
    ListDirectoryTool
)

# Import API wrappers
from langchain_community.utilities import (
    WikipediaAPIWrapper,
    ArxivAPIWrapper
)

# Import Python execution tool
from langchain_experimental.tools import PythonREPLTool

# Import operating system module
import os


# ============================================================
# TOOL 1: DUCKDUCKGO SEARCH
# ============================================================

# Purpose:
# Search for information available on the internet.
# Useful for current news and general web searches.

# Initialize the search tool
search_tool = DuckDuckGoSearchRun()

# Execute the search query
result = search_tool.invoke("Top news in India today")

# Display results
print("\n========== DUCKDUCKGO SEARCH ==========\n")
print(result)


# ============================================================
# TOOL 2: SHELL TOOL
# ============================================================

# Purpose:
# Execute operating system commands.
# Example: List files and folders.

# Initialize ShellTool
shell_tool = ShellTool()

# Windows command to list files
command = "dir"

# Execute the command
result = shell_tool.invoke(command)

# Display results
print("\n========== SHELL TOOL ==========\n")
print(result)


# ============================================================
# TOOL 3: WIKIPEDIA TOOL
# ============================================================

# Purpose:
# Retrieve information from Wikipedia.
# Useful for general knowledge and historical information.

# Configure Wikipedia API
wiki_wrapper = WikipediaAPIWrapper(
    top_k_results=2,
    doc_content_chars_max=1000
)

# Initialize Wikipedia tool
wiki_tool = WikipediaQueryRun(
    api_wrapper=wiki_wrapper
)

# Search Wikipedia
result = wiki_tool.invoke("Artificial Intelligence")

# Display results
print("\n========== WIKIPEDIA TOOL ==========\n")
print(result)


# ============================================================
# TOOL 4: ARXIV RESEARCH TOOL
# ============================================================

# Purpose:
# Search academic research papers.
# Useful for AI, Machine Learning and LLM research.

# Configure Arxiv API
arxiv_wrapper = ArxivAPIWrapper(
    top_k_results=2,
    doc_content_chars_max=1500
)

# Initialize Arxiv tool
arxiv_tool = ArxivQueryRun(
    api_wrapper=arxiv_wrapper
)

# Search research papers
result = arxiv_tool.invoke(
    "Retrieval Augmented Generation"
)

# Display results
print("\n========== ARXIV RESEARCH TOOL ==========\n")
print(result)


# ============================================================
# TOOL 5: PYTHON REPL TOOL
# ============================================================

# Purpose:
# Execute Python code dynamically.
# Useful for calculations and Python operations.

# Initialize Python REPL tool
python_tool = PythonREPLTool()

# Python code to execute
python_code = """
a = 10
b = 20

result = a + b

print("Addition Result:", result)
"""

# Execute Python code
result = python_tool.invoke(python_code)

# Display results
print("\n========== PYTHON REPL TOOL ==========\n")
print(result)


# ============================================================
# TOOL 6: LIST DIRECTORY TOOL
# ============================================================

# Purpose:
# List files and folders inside a directory.

# Initialize directory tool
directory_tool = ListDirectoryTool()

# Get current working directory
current_directory = os.getcwd()

# List directory contents
result = directory_tool.invoke({
    "dir_path": current_directory
})

# Display results
print("\n========== LIST DIRECTORY TOOL ==========\n")
print(result)


# ============================================================
# DISPLAY TOOL INFORMATION
# ============================================================

# Store all initialized tools in a list
tools = [
    search_tool,
    shell_tool,
    wiki_tool,
    arxiv_tool,
    python_tool,
    directory_tool
]

# Display tool name, description and arguments
for tool in tools:

    print("\n======================================")

    print("Tool Name:", tool.name)

    print("Description:", tool.description)

    print("Arguments:", tool.args)

    print("======================================")
