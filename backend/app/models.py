from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class Customer(BaseModel):
    _id: Optional[str] = None
    name: Optional[str] = None
    company: Optional[str] = None
    email: Optional[str] = None
    industry: Optional[str] = None
    status: Optional[str] = None
    deal_value: Optional[float] = None
    last_contact: Optional[str] = None


class PaginatedCustomers(BaseModel):
    total: int
    page: int
    limit: int
    data: list[Customer]


class AIQuestion(BaseModel):
    question: str = Field(..., min_length=3, max_length=500)


class AIResponse(BaseModel):
    answer: str
    key_points: list[str]
    recommendations: list[str]
