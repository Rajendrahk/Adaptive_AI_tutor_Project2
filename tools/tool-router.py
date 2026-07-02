from tools.calculator import calculator
from tools.notes_search import search_notes
from tools.python_executor import execute_python


def call_tool(tool_name, value):

    if tool_name == "calculator":
        return calculator(value)

    if tool_name == "notes":
        return search_notes(value)

    if tool_name == "python":
        return execute_python(value)

    return "Unknown tool"