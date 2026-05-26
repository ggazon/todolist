from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from backend.database import SessionLocal
from backend.models import Task
from backend.schemas import (
    TaskCreate,
    TaskResponse,
    TaskUpdate
)

router = APIRouter()


# Dependency
def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# CREATE
@router.post(
    "/tasks",
    response_model=TaskResponse
)
def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db)
):

    new_task = Task(
        title=task.title,
        description=task.description,
        priority=task.priority,
        category=task.category,
        deadline=task.deadline
    )

    db.add(new_task)

    db.commit()

    db.refresh(new_task)

    return new_task


# GET ALL
@router.get(
    "/tasks",
    response_model=List[TaskResponse]
)
def get_tasks(
    db: Session = Depends(get_db)
):

    tasks = db.query(Task).all()

    return tasks


# UPDATE
@router.put("/tasks/{task_id}")
def update_task(
    task_id: int,
    updated_task: TaskUpdate,
    db: Session = Depends(get_db)
):

    task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if not task:
        return {"error": "Task not found"}

    task.title = updated_task.title
    task.description = updated_task.description
    task.priority = updated_task.priority
    task.category = updated_task.category
    task.deadline = updated_task.deadline
    task.completed = updated_task.completed

    # Если задача выполнена
    if task.completed:

        task.status = "completed"

        task.completed_at = datetime.utcnow()

        if task.deadline and task.completed_at <= task.deadline:
            task.completion_status = "on_time"
        else:
            task.completion_status = "late"

    else:
        task.status = "in_progress"

    db.commit()

    db.refresh(task)

    return task


# DELETE
@router.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db)
):

    task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if not task:
        return {"error": "Task not found"}

    db.delete(task)

    db.commit()

    return {"message": "Task deleted"}