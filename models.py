from pydantic import BaseModel
from typing import Optional


# Schema for creating a new FAQ (used in POST request body)
class FAQCreate(BaseModel):
    question: str
    answer: str
    category: Optional[str] = "General"


# Schema for updating an existing FAQ (all fields are optional)
class FAQUpdate(BaseModel):
    question: Optional[str] = None
    answer: Optional[str] = None
    category: Optional[str] = None


# Schema for the response (includes the auto-generated id)
class FAQResponse(BaseModel):
    id: int
    question: str
    answer: str
    category: str
