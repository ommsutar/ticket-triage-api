from typing import Literal
from pydantic import BaseModel, Field, EmailStr, ConfigDict


class TicketCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=10)
    customer_email: EmailStr


class TicketResponse(BaseModel):
    id: int
    title: str
    description: str
    customer_email: str
    status: str
    priority: str
    category: str

    model_config = ConfigDict(from_attributes=True)

class TicketStatusUpdate(BaseModel):
    status: Literal["open", "in_progress", "resolved", "closed"]    
