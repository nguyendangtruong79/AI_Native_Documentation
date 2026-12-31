import pytest

from calculator import ExpressionError, calculate


@pytest.mark.parametrize(
    ("expression", "expected"),
    [("1+2", 3), (" 10 + 20 ", 30), ("1.5 + 2", 3.5), ("-5 + 2", -3), ("5 + -2", 3)],
)
def test_calculate(expression, expected):
    assert calculate(expression) == expected


@pytest.mark.parametrize(
    "expression", ["", "1", "1 +", "+ 1", "1 + 2 + 3", "1 - 2", "a + b", "(1 + 2)"]
)
def test_invalid_expression(expression):
    with pytest.raises(ExpressionError):
        calculate(expression)
