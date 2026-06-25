import re


def extract_expression(query: str) -> str:
    """
    Extract a mathematical expression from a natural language query.

    Example:
    "What is 25 * 14?" → "25 * 14"
    """

    expression = re.sub(
        r"[^0-9+\-*/(). ]",
        "",
        query
    )

    return expression.strip()