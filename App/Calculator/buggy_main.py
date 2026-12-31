from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

from calculator import ExpressionError, calculate


class CalculationRequest(BaseModel):
    id: int | None = None
    expression: str


class CalculationResponse(BaseModel):
    id: int | None
    result: int | float


class Task(CalculationResponse):
    expression: str


app = FastAPI(title="Calculator Service (bản luyện review)")

# Lưu in-memory: dữ liệu mất khi restart server.
tasks: dict[int | None, Task] = {}


def calculate_or_400(expression: str) -> int | float:
    try:
        return calculate(expression)
    except ExpressionError as error:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, str(error)) from error


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/calculate")
async def calculate_expression(request: CalculationRequest) -> CalculationResponse:
    return CalculationResponse(
        id=request.id, result=calculate_or_400(request.expression)
    )


@app.post("/tasks")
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
    return tasks[task_id]


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: int) -> None:
    tasks.pop(task_id, None)
