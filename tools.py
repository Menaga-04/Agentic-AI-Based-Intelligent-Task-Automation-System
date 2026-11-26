
import re
import ast
import operator
from datetime import datetime


def calculator(task):
    """Safely evaluates basic mathematical expressions."""

    expression = task.lower()

    replacements = {
        "calculate": "",
        "what is": "",
        "add": "+",
        "plus": "+",
        "subtract": "-",
        "minus": "-",
        "multiply": "*",
        "multiplied by": "*",
        "times": "*",
        "divide": "/",
        "divided by": "/"
    }

    for word, symbol in replacements.items():
        expression = expression.replace(word, symbol)

    expression = expression.replace("?", "").strip()

    # Keep only mathematical characters
    expression = re.sub(r"[^0-9+\-*/(). ]", "", expression)

    try:
        tree = ast.parse(expression, mode="eval")

        allowed_operators = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv
        }

        def evaluate(node):
            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            if isinstance(node, ast.Constant) and type(node.value) in (int, float):
                return node.value

            if isinstance(node, ast.BinOp) and type(node.op) in allowed_operators:
                left = evaluate(node.left)
                right = evaluate(node.right)
                return allowed_operators[type(node.op)](left, right)

            if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
                value = evaluate(node.operand)
                return -value if isinstance(node.op, ast.USub) else value

            raise ValueError("Unsupported mathematical expression")

        answer = evaluate(tree)
        return f"The answer is {answer}"

    except ZeroDivisionError:
        return "Cannot divide by zero."

    except Exception:
        return "Sorry, I could not understand that calculation."


def get_date_time():
    """Returns the current date and time."""

    now = datetime.now()

    return (
        f"Today's date is {now.strftime('%d-%m-%Y')} "
        f"and the current time is {now.strftime('%I:%M %p')}."
    )
