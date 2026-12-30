# Review code do AI tạo ngày 3012

> **File được review:** [`App/Calculator/buggy_main.py`](../../App/Calculator/buggy_main.py)

## Lỗi 1 - Không kiểm tra phần tử có tồn tại trước khi xoá

```python
@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: int) -> None:
    tasks.pop(task_id, None)
```

- Hàm này khi người dùng yêu cầu xoá sản phẩm gì thì cũng sẽ xoá đúng sản phẩm ấy, tuy nhiên nếu trong dict `tasks` không tồn tại một cặp key-value nào có key là `task_id` sẽ dẫn đến chả xoá gì nhưng vẫn trả về 204 như đã xoá thành công.

## Lỗi 2 - Chưa kiểm tra phần tử có tồn tại không trước khi trả về

```python
@app.get("/tasks/{task_id}")
async def get_task(task_id: int) -> Task:
    return tasks[task_id]
```

- Hàm này khi người dùng yêu cầu lấy sản phẩm gì thì cũng sẽ trả về đúng sản phẩm đó, tuy nhiên nếu trong dict `tasks` không tồn tại một cặp key-value nào có key là `task_id` sẽ dẫn đến lỗi `KeyError`

## Lỗi 3 - Mặc định trả về 200 chứ không phải là status code đúng.

```python
@app.post("/tasks")
async def create_task(request: CalculationRequest) -> CalculationResponse:
    if request.id in tasks:
        raise HTTPException(status.HTTP_409_CONFLICT, f"Task {request.id} đã tồn tại")
    result = calculate_or_400(request.expression)
    tasks[request.id] = Task(
        id=request.id, expression=request.expression, result=result
    )
    return CalculationResponse(id=request.id, result=result)
```

- Cái này thực tế không hẳn là lỗi lắm, tuy nhiên thực tế nếu trong đúng trường hợp này thì nên trả status code là 201.
