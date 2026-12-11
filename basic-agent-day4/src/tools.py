from datetime import datetime


def calculator(a: float, b: float, operation: str):
    """
    Perform a basic arithmetic operation.

    Args:
        a: First number.
        b: Second number.
        operation: One of add, subtract, multiply, divide.

    Returns:
        Calculation result.
    """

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

    else:
        return f"Error: unsupported operation '{operation}'"


def get_current_time():
    """
    Return the current local system time.
    """

    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def execute_tool(name: str, arguments: dict):
    """
    Execute a tool according to its name.
    """

    if name == "calculator":
        return calculator(**arguments)

    elif name == "get_current_time":
        return get_current_time()

    else:
        raise ValueError(f"Unknown tool: {name}")