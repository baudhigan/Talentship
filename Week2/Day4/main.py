from fastapi import FastAPI, status, Response, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine    

app = FastAPI()

class TodoCreate(BaseModel):
    title: str
    description: str
    completed: bool = False

class TodoPatch(BaseModel):
    title: str | None = None
    description: str | None = None
    completed: bool | None = None

todos = {}

@app.post("/todos", status_code = status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate):
    todo_id = max(todos.keys(), default=0) + 1
    todo_data = {
        "todo_id": todo_id,
        **todo.model_dump()
    }
    todos[todo_id] = todo_data
    return todo_data

@app.get("/todos")
def get_all_todos():
    return list(todos.values())


@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    if todo_id not in todos:
        return HTTPException(
            status_code=404,
            detail="Todo Not Found"
        )
    else:
        return todos[todo_id]
    

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, todo: TodoCreate):
    if todo_id not in todos:
        return HTTPException(
            status_code=404,
            detail="Todo Not Found"
        )
    updated_todo = {
        "todo_id": todo_id,
        **todo.model_dump()
    }
    todos[todo_id] = updated_todo
    return updated_todo


@app.patch("/todos/{todo_id}")
def update_data(todo_id: int, todo: TodoPatch):
    if todo_id not in todos:
        return HTTPException(
            status_code=404,
            detail="Todo Not Found"
        )
    updated_data = todo.model_dump(exclude_unset=True)
    todos[todo_id].update(updated_data)
    return todos[todo_id]


@app.delete("/todos/{todo_id}", status_code = status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int):
    if todo_id not in todos:
        return HTTPException(
            status_code=404,
            detail="Todo Not Found"
        )
    del todos[todo_id]

    return Response(status_code=status.HTTP_204_NO_CONTENT)