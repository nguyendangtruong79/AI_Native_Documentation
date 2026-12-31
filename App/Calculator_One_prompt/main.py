from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from calculator import ExpressionError, calculate

app = FastAPI(title="Calculator API")


class CalculateRequest(BaseModel):
    expression: str = Field(min_length=1, max_length=200, examples=["(1 + 2) * 3"])


class CalculateResponse(BaseModel):
    expression: str
    result: int | float


@app.post("/calculate")
def calculate_expression(request: CalculateRequest) -> CalculateResponse:
    try:
        result = calculate(request.expression)
    except ExpressionError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return CalculateResponse(expression=request.expression, result=result)
