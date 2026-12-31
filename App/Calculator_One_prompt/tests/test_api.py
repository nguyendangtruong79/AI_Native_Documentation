import pytest
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def post(expression):
    return client.post("/calculate", json={"expression": expression})


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("1 + 2 * 3", 7),
        ("(1 + 2) * 3", 9),
        ("10 / 4", 2.5),
        ("7 // 2", 3),
        ("7 % 4", 3),
        ("2 ** 3 ** 2", 512),
        ("-2 ** 2", -4),
        ("-(3 - 5)", 2),
        ("  1.5 + 1.5 ", 3),
        ("2 ** -1", 0.5),
        ("2 ** 1000", 2**1000),
    ],
)
def test_valid_expression(expression, expected):
    response = post(expression)
    assert response.status_code == 200
    assert response.json() == {"expression": expression, "result": expected}


@pytest.mark.parametrize(
    ("expression", "detail"),
    [
        ("1 / 0", "Không thể chia cho 0"),
        ("0 ** -1", "Không thể chia cho 0"),
        ("1 +", "Biểu thức sai cú pháp"),
        ("   ", "Biểu thức sai cú pháp"),
        ("(" * 200, "Biểu thức sai cú pháp"),
        ("9 ** 9 ** 9", "Kết quả quá lớn"),
        ("*".join(["9**323"] * 28), "Kết quả quá lớn"),
        ("1e999", "Kết quả quá lớn"),
        ("10.0 ** 400", "Kết quả quá lớn"),
        ("(-8) ** 0.5", "Không hỗ trợ số phức"),
        ("True + 1", "Chỉ hỗ trợ giá trị số"),
        ("'a' * 3", "Chỉ hỗ trợ giá trị số"),
    ],
)
def test_invalid_expression(expression, detail):
    response = post(expression)
    assert response.status_code == 400
    assert response.json()["detail"] == detail


@pytest.mark.parametrize("expression", ["__import__('os').system('id')", "abs(1)", "x + 1", "2 ^ 3"])
def test_rejects_anything_but_arithmetic(expression):
    response = post(expression)
    assert response.status_code == 400
    assert response.json()["detail"].startswith("Chỉ hỗ trợ số")


@pytest.mark.parametrize("body", [{}, {"expression": ""}, {"expression": "1" * 201}, {"expression": 5}])
def test_invalid_body(body):
    assert client.post("/calculate", json=body).status_code == 422
