from fastapi import APIRouter
from backend.database import SessionLocal
from backend.models import Task

router = APIRouter()


@router.get("/statistics")
def get_statistics():

    db = SessionLocal()

    tasks = db.query(Task).all()

    total_tasks = len(tasks)

    completed_tasks = len([
        task for task in tasks
        if task.completed
    ])

    overdue_tasks = len([
        task for task in tasks
        if task.status == "overdue"
    ])

    in_progress_tasks = len([
        task for task in tasks
        if task.status == "in_progress"
    ])

    planned_tasks = len([
        task for task in tasks
        if task.status == "planned"
    ])

    # Процент выполнения
    completion_rate = 0

    if total_tasks > 0:
        completion_rate = (
            completed_tasks / total_tasks
        ) * 100

    # Процент просрочек
    overdue_rate = 0

    if total_tasks > 0:
        overdue_rate = (
            overdue_tasks / total_tasks
        ) * 100

    # Категории
    categories = {}

    for task in tasks:

        category = task.category

        if category not in categories:
            categories[category] = 0

        categories[category] += 1

    # Приоритеты
    priorities = {}

    for task in tasks:

        priority = task.priority

        if priority not in priorities:
            priorities[priority] = 0

        priorities[priority] += 1

    return {
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "overdue_tasks": overdue_tasks,
        "planned_tasks": planned_tasks,
        "in_progress_tasks": in_progress_tasks,
        "completion_rate": round(completion_rate, 2),
        "overdue_rate": round(overdue_rate, 2),
        "categories": categories,
        "priorities": priorities
    }