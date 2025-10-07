from typing import Optional
from pydantic import BaseModel, Field


class Section(BaseModel):
    heading: Optional[str] = Field(default=None)
    content: str


class Part(BaseModel):
    heading: str
    sections: list[Section]


class Page(BaseModel):
    url: str
    parts: list[Part]
