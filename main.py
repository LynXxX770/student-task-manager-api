
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Student Task Manager API",
    description="An API for managing student assignments and tasks",
    version="1.0.0"
)

tasks = []
next_id = 1


class Task(BaseModel):
    title: str
    description: str = ""
    completed: bool = False


@app.get("/")
def home():
    return {
        "message": "Welcome to the Student Task Manager API!"
    }


@app.get("/tasks")
def get_tasks():
    return tasks


@app.post("/tasks")
def create_task(task: Task):
    global next_id

    new_task = {
        "id": next_id,
        **task.model_dump()
    }

    tasks.append(new_task)
    next_id += 1

    return new_task


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return {"message": "Task deleted successfully"}

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )
  
