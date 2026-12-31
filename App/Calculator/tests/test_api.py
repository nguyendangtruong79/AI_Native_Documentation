import pytest
from fastapi.testclient import TestClient

from main import app, tasks

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_tasks():
    tasks.clear()


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.parametrize(
    ("expression", "expected"),
    [("1 + 2", 3), ("1.5 + 2", 3.5), ("-5 + 2", -3)],
)
def test_calculate(expression, expected):
    response = client.post("/calculate", json={"id": 1, "expression": expression})
    assert response.status_code == 200
    assert response.json() == {"id": 1, "result": expected}
    assert client.get("/tasks").json() == []


@pytest.mark.parametrize("path", ["/calculate", "/tasks"])
@pytest.mark.parametrize(
    "expression",
    ["1 +", "1 + 2 + 3", "2 * 3", "abc"],
)
def test_invalid_expression_returns_400(path, expression):
    response = client.post(path, json={"id": 1, "expression": expression})
    assert response.status_code == 400
    assert client.get("/tasks").json() == []


@pytest.mark.parametrize("path", ["/calculate", "/tasks"])
@pytest.mark.parametrize(
    "body",
    [
        {},
        {"id": 1},
        {"expression": "1 + 1"},
        {"id": "1", "expression": "1 + 1"},
        {"id": 1, "expression": "   "},
        {"id": 1, "expression": 5},
        {"id": 1, "expression": "1" * 201},
    ],
)
def test_invalid_body_returns_422(path, body):
    assert client.post(path, json=body).status_code == 422


def test_task_lifecycle():
    created = client.post("/tasks", json={"id": 1, "expression": "1 + 1"})
    assert created.status_code == 201
    assert created.json() == {"id": 1, "result": 2}

    task = {"id": 1, "expression": "1 + 1", "result": 2}
    assert client.get("/tasks").json() == [task]
    assert client.get("/tasks/1").json() == task

    assert client.delete("/tasks/1").status_code == 204
    assert client.get("/tasks/1").status_code == 404


def test_duplicate_id_returns_409_and_keeps_original():
    client.post("/tasks", json={"id": 1, "expression": "1 + 1"})
    response = client.post("/tasks", json={"id": 1, "expression": "5 + 5"})
    assert response.status_code == 409
    assert client.get("/tasks/1").json()["result"] == 2


def test_unknown_id_returns_404():
    assert client.get("/tasks/999").status_code == 404
    assert client.delete("/tasks/999").status_code == 404
