from pydantic import BaseModel, Field, field_validator
from typing import Literal, Any
from datetime import datetime


Priority = Literal["low", "medium", "high"]
Status = Literal["open", "in_progress", "closed"]

# Ticket create schema
class TicketCreate(BaseModel):
    subject: str = Field(min_length=1, max_length=100)
    description: str
    priority: Priority

    @field_validator("subject","description")
    @classmethod
    def validate_subject(cls, value : str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Field cannot be empty")

        return value

# Ticket update schema
class TicketUpdate(BaseModel):
    subject: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = None
    priority: Priority | None = None
    status: Status | None = None

    @field_validator("subject", "description", "priority", "status", mode="before")
    @classmethod
    def check_null_values(cls, value : Any) -> Any:
        if value is None:
            raise ValueError("Value cannot be null")

        if isinstance(value, str):
            value = value.strip()

            if not value:
                raise ValueError("Value cannot be empty")

        return value

# Ticket show schema
class TicketOut(BaseModel):
    id: int
    subject: str
    description: str
    priority: Priority
    status: Status
    created_at: datetime
