from datetime import datetime
from pathlib import Path
import os

from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / ".env")

tavily_client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

def search_web(query: str):
    result = tavily_client.search(
        query=query,
        max_results=5,
    )

    simplified_results = []

    for item in result.get("results", []):
        simplified_results.append(
            {
                "title": item.get("title"),
                "url": item.get("url"),
                "content": item.get("content"),
                "score": item.get("score"),
            }
        )

    return {
        "query": query,
        "results": simplified_results,
    }

    return result
def calculator(a: float, b: float, operation: str):

    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":
        if b == 0:
            return "Error: division by zero"

        return a / b

    return f"Unknown operation: {operation}"


def get_current_time():

    return datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )


def write_file(
    path: str,
    content: str,
):

    file_path = Path(path)

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    file_path.write_text(
        content,
        encoding="utf-8",
    )

    return f"File saved to {file_path}"


def read_file(path: str):

    file_path = Path(path)

    if not file_path.exists():
        return f"File not found: {path}"

    return file_path.read_text(
        encoding="utf-8"
    )


def execute_tool(
    name: str,
    arguments: dict,
):

    if name == "calculator":
        return calculator(**arguments)

    elif name == "get_current_time":
        return get_current_time()

    elif name == "write_file":
        return write_file(**arguments)

    elif name == "read_file":
        return read_file(**arguments)
    
    elif name == "search_web":
        return search_web(**arguments)

    else:
        raise ValueError(
            f"Unknown tool: {name}"
        )