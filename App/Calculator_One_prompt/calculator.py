"""Tính biểu thức số học an toàn: duyệt AST theo whitelist, không dùng eval()."""

import ast
import math
import operator

MAX_BITS = 1024  # Giới hạn độ lớn số nguyên, tránh các phép như 9**9**9 làm treo server


class ExpressionError(ValueError):
    """Biểu thức không hợp lệ hoặc không tính được."""


def _power(base: int | float, exponent: int | float) -> int | float:
    if isinstance(base, int) and isinstance(exponent, int) and exponent > 0:
        # Cận dưới số bit của kết quả; phải kiểm tra trước khi tính.
        if (abs(base).bit_length() - 1) * exponent > MAX_BITS:
            raise ExpressionError("Kết quả quá lớn")
    return base**exponent


_BINARY = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: _power,
}
_UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}


def _check(value: object) -> int | float:
    # So sánh type chính xác để loại bool (là subclass của int).
    if type(value) is int:
        if value.bit_length() > MAX_BITS:
            raise ExpressionError("Kết quả quá lớn")
        return value
    if type(value) is float:
        if not math.isfinite(value):
            raise ExpressionError("Kết quả quá lớn")
        return value
    if type(value) is complex:
        raise ExpressionError("Không hỗ trợ số phức")
    raise ExpressionError("Chỉ hỗ trợ giá trị số")


def _evaluate(node: ast.expr) -> int | float:
    if isinstance(node, ast.Constant):
        return _check(node.value)
    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY:
        left, right = _evaluate(node.left), _evaluate(node.right)
        return _check(_BINARY[type(node.op)](left, right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY:
        return _check(_UNARY[type(node.op)](_evaluate(node.operand)))
    raise ExpressionError("Chỉ hỗ trợ số, dấu ngoặc và các phép + - * / // % **")


def calculate(expression: str) -> int | float:
    try:
        tree = ast.parse(expression.strip(), mode="eval")
    except (SyntaxError, ValueError, MemoryError, RecursionError) as exc:
        raise ExpressionError("Biểu thức sai cú pháp") from exc

    try:
        return _evaluate(tree.body)
    except ZeroDivisionError as exc:
        raise ExpressionError("Không thể chia cho 0") from exc
    except OverflowError as exc:
        raise ExpressionError("Kết quả quá lớn") from exc
