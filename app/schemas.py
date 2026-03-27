from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


class TextStatus(str, Enum):
    draft = "draft"
    published = "published"
    archived = "archived"


class TextPriority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


class TextCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=5, max_length=500)
    priority: TextPriority = TextPriority.medium


class TextUpdate(BaseModel):
    title: Optional[str] = Field(default=None, max_length=100)
    description: Optional[str] = Field(default=None, max_length=500)
    priority: Optional[TextPriority] = None
    status: Optional[TextStatus] = None


class TextOut(BaseModel):
    id: str
    title: str
    description: str
    priority: TextPriority
    status: TextStatus
