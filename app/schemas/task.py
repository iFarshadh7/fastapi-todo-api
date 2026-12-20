from datetime import datetime
from pydantic import BaseModel, ConfigDict
from app.models.enums import TaskStatus


class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    status: TaskStatus = TaskStatus.PENDING


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    status: TaskStatus
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
class TaskUpdate(BaseModel):
    title: str
    description: str | None
    status: TaskStatus
    
class TaskPartialUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: TaskStatus | None = None