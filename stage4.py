from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app = FastAPI()

# In-memory task storage
tasks = [
    {"id": 1, "title": "Learn Python", "done": True},
    {"id": 2, "title": "Build a FastAPI project", "done": False},
    {"id": 3, "title": "Learn Git", "done": False}
]
class TaskCreate(BaseModel):
    title: str
    



class TaskUpdate(BaseModel):
    title: str | None = None
    done: bool | None = None

# Root endpoint: API information
@app.get("/")
def root():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "ok"}


# Get all tasks
@app.get("/tasks")
def get_tasks():
    return tasks


# Get one task by ID
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail=f"Task {task_id} not found"
    )
    
    
    
    
    
@app.post("/tasks", status_code=201)
def create_task(task_data: TaskCreate):
    title = task_data.title.strip()

    if not title:
        raise HTTPException(
            status_code=400,
            detail="Task title cannot be empty"
        )

    new_id = max(task["id"] for task in tasks) + 1

    new_task = {
        "id": new_id,
        "title": title,
        "done": False
    }

    tasks.append(new_task)

    return new_task


@app.put("/tasks/{task_id}")
def update_task(task_id: int, task_data: TaskUpdate):
    for task in tasks:
        if task["id"] == task_id:

            updates = task_data.model_dump(exclude_unset=True)

            if not updates:
                raise HTTPException(
                    status_code=400,
                    detail="No fields provided for update"
                )

            if "title" in updates:
                if not updates["title"].strip():
                    raise HTTPException(
                        status_code=400,
                        detail="Task title cannot be empty"
                    )

                task["title"] = updates["title"].strip()

            if "done" in updates:
                task["done"] = updates["done"]

            return task

    raise HTTPException(
        status_code=404,
        detail=f"Task {task_id} not found"
    )
    
    
    
@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return

    raise HTTPException(
        status_code=404,
        detail=f"Task {task_id} not found"
    )