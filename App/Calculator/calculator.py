import re

NUMBER = r"\s*(-?\d+(?:\.\d+)?)\s*"


class ExpressionError(ValueError):
    """Biểu thức không hợp lệ."""


def to_number(text):
    return float(text) if "." in text else int(text)


def calculate(expression):
    match = re.fullmatch(NUMBER + r"\+" + NUMBER, expression)
    if match is None:
        raise ExpressionError("Biểu thức phải có dạng A+B")
    a, b = match.groups()
    return to_number(a) + to_number(b)
