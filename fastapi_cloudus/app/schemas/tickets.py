from pydantic import BaseModel,Field
from typing import Literal
from datetime import datetime

class TicketCreate(BaseModel):
    subject:str = Field(min_length=1, max_length=100)
    description : str
    priority : Literal['low','medium','high']

class TicketUpdate(BaseModel):
    subject: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = None
    priority: Literal["low", "medium", "high"] | None = None
    status: Literal["open", "in_progress", "closed"] | None = None

class TicketOut(BaseModel):
    id:int
    subject:str
    description : str
    priority : str
    status : str
    created_at: datetime

