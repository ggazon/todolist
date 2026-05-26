from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: str
    category: str
    deadline: datetime

class TaskResponse(TaskCreate):
    id: int
    status: str
    completed: bool
    created_at: datetime
    completed_at: Optional[datetime]

    class Config:
        from_attributes = True
class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[str] = None
    category: Optional[str] = None
    deadline: Optional[datetime] = None
    status: Optional[str] = None
    completed: Optional[bool] = None

class SubtaskCreate(BaseModel):
    title: str


class SubtaskResponse(BaseModel):
    id: int
    title: str
    completed: bool
    task_id: int

    class Config:
        from_attributes = True
class SubtaskUpdate(BaseModel):
    completed: bool