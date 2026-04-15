from fastapi import APIRouter, HTTPException

from models import Task, TaskCreate, TaskUpdate

router = APIRouter()

# In-memory store — replace with a real DB in production
_store: dict[int, Task] = {}
_counter: int = 0


def _next_id() -> int:
    global _counter
    _counter += 1
    return _counter


@router.get("/", response_model=list[Task], summary="List all tasks")
def list_tasks():
    return list(_store.values())


@router.post("/", response_model=Task, status_code=201, summary="Create a task")
def create_task(payload: TaskCreate):
    task = Task(id=_next_id(), **payload.model_dump())
    _store[task.id] = task
    return task


@router.get("/{task_id}", response_model=Task, summary="Get a task by ID")
def get_task(task_id: int):
    task = _store.get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.put("/{task_id}", response_model=Task, summary="Update a task")
def update_task(task_id: int, payload: TaskUpdate):
    task = _store.get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    updated = task.model_copy(update={k: v for k, v in payload.model_dump().items() if v is not None})
    _store[task_id] = updated
    return updated


@router.delete("/{task_id}", status_code=204, summary="Delete a task")
def delete_task(task_id: int):
    if task_id not in _store:
        raise HTTPException(status_code=404, detail="Task not found")
    del _store[task_id]
