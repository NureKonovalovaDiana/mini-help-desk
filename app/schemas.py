from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Category = Literal["software", "hardware", "service", "other"]
Priority = Literal["low", "medium", "high"]
Status = Literal["OPEN", "IN_PROGRESS", "CLOSED"]
Role = Literal["requester", "specialist"]


class UserResponse(BaseModel):
    id: int
    name: str
    role: Role


class TicketCreate(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    title: str = Field(min_length=3, max_length=120)
    description: str = Field(default="", max_length=2000)
    category: Category = "other"
    priority: Priority = "medium"
    requester_id: int = Field(gt=0)


class TicketResponse(BaseModel):
    id: int
    title: str
    description: str
    category: Category
    priority: Priority
    status: Status
    requester_id: int
    assignee_id: int | None
    created_at: str
    updated_at: str
