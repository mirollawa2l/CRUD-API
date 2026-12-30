
from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field


# ==========================================
# 1. Application Configuration
# ==========================================

app = FastAPI(
    title="Task API",
    description="A simple CRUD REST API built with Python and FastAPI.",
    version="1.0.0"
)


# ==========================================
# 2. In-Memory Task Storage
# ==========================================

tasks = [
    {"id": 1, "title": "Learn Python", "done": True},
    {"id": 2, "title": "Build a FastAPI project", "done": False},
    {"id": 3, "title": "Learn Git", "done": False}
]


# ==========================================
# 3. Request Models
# ==========================================

class TaskCreate(BaseModel):
    title: str = Field(..., description="The title of the new task")


class TaskUpdate(BaseModel):
    title: str | None = Field(
        default=None,
        description="Updated task title"
    )
    done: bool | None = Field(
        default=None,
        description="Task completion status"
    )


# ==========================================
# 4. Custom Error Handling
# ==========================================

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=400,
        content={"error": "Invalid request body"}
    )


# ==========================================
# 5. Root and Health Endpoints
# ==========================================

@app.get("/", summary="Get API information")
def root():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }


@app.get("/health", summary="Check API health")
def health_check():
    return {"status": "ok"}


# ==========================================
# 6. Read Endpoints
# ==========================================

@app.get(
    "/tasks",
    summary="Get all tasks",
    description="Retrieve all available tasks."
)
def get_tasks():
    return tasks


@app.get(
    "/tasks/{task_id}",
    summary="Get a task by ID",
    description="Retrieve one task using its unique ID."
)
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail=f"Task {task_id} not found"
    )


# ==========================================
# 7. Create Endpoint
# ==========================================

@app.post(
    "/tasks",
    status_code=201,
    summary="Create a task",
    description="Create a new task with a title."
)
def create_task(task_data: TaskCreate):
    title = task_data.title.strip()

    if not title:
        raise HTTPException(
            status_code=400,
            detail="Task title cannot be empty"
        )

    # Generate the next available ID
    new_id = max(task["id"] for task in tasks) + 1

    new_task = {
        "id": new_id,
        "title": title,
        "done": False
    }

    tasks.append(new_task)

    return new_task


# ==========================================
# 8. Update Endpoint
# ==========================================

@app.put(
    "/tasks/{task_id}",
    summary="Update a task",
    description="Update the title, completion status, or both."
)
def update_task(task_id: int, task_data: TaskUpdate):

    # Find the requested task
    for task in tasks:
        if task["id"] == task_id:

            # Extract only fields supplied by the client
            updates = task_data.model_dump(exclude_unset=True)

            if not updates:
                raise HTTPException(
                    status_code=400,
                    detail="No fields provided for update"
                )

            # Validate and update the title
            if "title" in updates:
                if not isinstance(updates["title"], str):
                    raise HTTPException(
                        status_code=400,
                        detail="Task title must be a string"
                    )

                title = updates["title"].strip()

                if not title:
                    raise HTTPException(
                        status_code=400,
                        detail="Task title cannot be empty"
                    )

                task["title"] = title

            # Update completion status
            if "done" in updates:
                if not isinstance(updates["done"], bool):
                    raise HTTPException(
                        status_code=400,
                        detail="Task status must be a boolean"
                    )

                task["done"] = updates["done"]

            return task

    raise HTTPException(
        status_code=404,
        detail=f"Task {task_id} not found"
    )


# ==========================================
# 9. Delete Endpoint
# ==========================================

@app.delete(
    "/tasks/{task_id}",
    status_code=204,
    summary="Delete a task",
    description="Delete a task using its unique ID."
)
def delete_task(task_id: int):

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return

    raise HTTPException(
        status_code=404,
        detail=f"Task {task_id} not found"
    )
