from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

class TaskCreate(BaseModel):
    title: str
    description: str
    completed: bool = False

class Task(TaskCreate):
    id: int

tasks = [
    Task(id=1, title="Learn Python", description="Practice basics", completed=False),
    Task(id=2, title="Build API", description="Create task manager project", completed=True),
]

@app.get("/")
def home():
    return {'message': "Task Manager API is running!"}


@app.post("/tasks", response_model=Task)
def create_task(task: TaskCreate):
    task_data = task.dict()
    new_task = Task(id=len(tasks)+ 1, **task_data)
    tasks.append(new_task)
    return new_task

@app.get("/tasks", response_model=List[Task])
def get_task():
    return tasks

@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task
        raise HTTPException(status_code=404, detail="Task not found")
    
@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, updated_task: TaskCreate):
    for index, task in enumerate(tasks):
        if task.id == task_id:
            new_task = Task(id=task_id, **updated_task.dict())
            tasks[index] = new_task
            return new_task
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for index, task in enumerate(tasks):
        if task.id == task_id:
            deleted_task = tasks.pop(index)
            return {"message": "Task deleted", "task": deleted_task}
    raise HTTPException(status_code=404, detail="Task not found")