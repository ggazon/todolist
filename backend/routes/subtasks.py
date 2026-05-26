from fastapi import APIRouter
from backend.database import SessionLocal
from backend.models import Task, Subtask
from backend.schemas import SubtaskCreate
from backend.schemas import SubtaskCreate, SubtaskUpdate
from datetime import datetime

router = APIRouter()


# Создание подзадачи
@router.post("/tasks/{task_id}/subtasks")
def create_subtask(task_id: int, subtask: SubtaskCreate):

    db = SessionLocal()

    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        return {"error": "Task not found"}

    new_subtask = Subtask(
        title=subtask.title,
        task_id=task_id
    )

    db.add(new_subtask)
    db.commit()
    db.refresh(new_subtask)

    return new_subtask


# Получение подзадач задачи
@router.get("/tasks/{task_id}/subtasks")
def get_subtasks(task_id: int):

    db = SessionLocal()

    subtasks = db.query(Subtask).filter(
        Subtask.task_id == task_id
    ).all()

    return subtasks
@router.put("/subtasks/{subtask_id}")
def update_subtask(subtask_id: int, updated_subtask: SubtaskUpdate):

    db = SessionLocal()

    subtask = db.query(Subtask).filter(
        Subtask.id == subtask_id
    ).first()

    if not subtask:
        return {"error": "Subtask not found"}

    # Обновление completed
    subtask.completed = updated_subtask.completed

    db.commit()
    db.refresh(subtask)

    # Получаем все подзадачи основной задачи
    all_subtasks = db.query(Subtask).filter(
        Subtask.task_id == subtask.task_id
    ).all()

    # Проверяем: выполнены ли все
    all_completed = all(s.completed for s in all_subtasks)

    # Получаем основную задачу
    task = db.query(Task).filter(
        Task.id == subtask.task_id
    ).first()

    # Если все выполнены
    if all_completed:

        task.completed = True
        task.status = "completed"
        task.completed_at = datetime.utcnow()

        # Проверка вовремя/невовремя
        if task.deadline and task.completed_at <= task.deadline:
            task.completion_status = "on_time"
        else:
            task.completion_status = "late"

    else:
        task.completed = False
        task.status = "in_progress"

    db.commit()

    return subtask
@router.put("/subtasks/{subtask_id}")
def update_subtask(subtask_id: int, updated_subtask: SubtaskUpdate):

    db = SessionLocal()

    subtask = db.query(Subtask).filter(
        Subtask.id == subtask_id
    ).first()

    if not subtask:
        return {"error": "Subtask not found"}

    # Обновление completed
    subtask.completed = updated_subtask.completed

    db.commit()
    db.refresh(subtask)

    # Получаем все подзадачи основной задачи
    all_subtasks = db.query(Subtask).filter(
        Subtask.task_id == subtask.task_id
    ).all()

    # Проверяем: выполнены ли все
    all_completed = all(s.completed for s in all_subtasks)

    # Получаем основную задачу
    task = db.query(Task).filter(
        Task.id == subtask.task_id
    ).first()

    # Если все выполнены
    if all_completed:

        task.completed = True
        task.status = "completed"
        task.completed_at = datetime.utcnow()

        # Проверка вовремя/невовремя
        if task.deadline and task.completed_at <= task.deadline:
            task.completion_status = "on_time"
        else:
            task.completion_status = "late"

    else:
        task.completed = False
        task.status = "in_progress"

    db.commit()

    return subtask