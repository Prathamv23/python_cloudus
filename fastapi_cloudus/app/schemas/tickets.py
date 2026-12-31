from pydantic import BaseModel, Field, field_validator
from typing import Literal
from datetime import datetime

# Ticket create schema
class TicketCreate(BaseModel):
    subject: str = Field(min_length=1, max_length=100)
    description: str
    priority: Literal["low", "medium", "high"]

    @field_validator("subject")
    @classmethod
    def validate_subject(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Subject cannot be empty")

        return value

# Ticket update schema
class TicketUpdate(BaseModel):
    subject: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = None
    priority: Literal["low", "medium", "high"] | None = None
    status: Literal["open", "in_progress", "closed"] | None = None

    @field_validator("subject", "description", "priority", "status", mode="before")
    @classmethod
    def check_null_values(cls, value):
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
    priority: str
    status: str
    created_at: datetime
