from sqlalchemy import Column, Integer, String, Boolean, DateTime
from backend.database import Base
from datetime import datetime
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)

    description = Column(String)

    priority = Column(String)

    category = Column(String)

    status = Column(String, default="planned")

    completed = Column(Boolean, default=False)

    created_at = Column(DateTime, default=datetime.utcnow)

    deadline = Column(DateTime)

    completed_at = Column(DateTime, nullable=True)

    completion_status = Column(String, nullable=True)

    subtasks = relationship("Subtask", back_populates="task")
class Subtask(Base):

    __tablename__ = "subtasks"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)

    completed = Column(Boolean, default=False)

    task_id = Column(Integer, ForeignKey("tasks.id"))

    task = relationship(
        "Task",
        back_populates="subtasks"
    )