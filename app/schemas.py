from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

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


class TicketUpdate(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    title: str | None = Field(
        default=None, min_length=3, max_length=120
    )
    description: str | None = Field(
        default=None, max_length=2000
    )
    category: Category | None = None
    priority: Priority | None = None
    assignee_id: int | None = Field(default=None, gt=0)

    @model_validator(mode="after")
    def validate_update(self):
        if not self.model_fields_set:
            raise ValueError("Update must not be empty")

        for field in self.model_fields_set:
            if field != "assignee_id" and getattr(self, field) is None:
                raise ValueError(f"{field} must not be null")

        return self


class TicketStatusUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: Status


class CommentCreate(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    author_id: int = Field(gt=0)
    text: str = Field(min_length=1, max_length=1000)


class CommentResponse(BaseModel):
    id: int
    ticket_id: int
    author_id: int
    text: str
    created_at: str
