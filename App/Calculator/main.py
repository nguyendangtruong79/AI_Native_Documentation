from typing import Annotated

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, StrictInt, StringConstraints

from calculator import ExpressionError, calculate


class CalculationRequest(BaseModel):
    id: StrictInt
    expression: Annotated[
        str, StringConstraints(strip_whitespace=True, min_length=1, max_length=200)
    ]


class CalculationResponse(BaseModel):
    id: int
    result: int | float


class Task(CalculationResponse):
    expression: str


app = FastAPI(title="Calculator Service")

# Lưu in-memory: dữ liệu mất khi restart server.
tasks: dict[int, Task] = {}


def calculate_or_400(expression: str) -> int | float:
    try:
        return calculate(expression)
    except ExpressionError as error:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, str(error)) from error


def get_task_or_404(task_id: int) -> Task:
    if task_id not in tasks:
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"Không tìm thấy task {task_id}")
    return tasks[task_id]


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/calculate")
async def calculate_expression(request: CalculationRequest) -> CalculationResponse:
    return CalculationResponse(
        id=request.id, result=calculate_or_400(request.expression)
    )


@app.post("/tasks", status_code=status.HTTP_201_CREATED)
async def create_task(request: CalculationRequest) -> CalculationResponse:
    if request.id in tasks:
        raise HTTPException(status.HTTP_409_CONFLICT, f"Task {request.id} đã tồn tại")
    result = calculate_or_400(request.expression)
    tasks[request.id] = Task(
        id=request.id, expression=request.expression, result=result
    )
    return CalculationResponse(id=request.id, result=result)


@app.get("/tasks")
async def list_tasks() -> list[Task]:
    return list(tasks.values())


@app.get("/tasks/{task_id}")
async def get_task(task_id: int) -> Task:
    return get_task_or_404(task_id)


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: int) -> None:
    get_task_or_404(task_id)
    del tasks[task_id]
