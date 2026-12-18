
from pydantic import BaseModel


class Publisher(BaseModel):
    name: str
    city: str


class BookCreate(BaseModel):
    title: str
    author: str
    year: int
    genre: str
    available: bool
    copies: int
    translator: str | None = None
    publisher: Publisher
    tags: list[str]


class BookUpdate(BaseModel):
    title: str | None = None
    author: str | None = None
    year: int | None = None
    genre: str | None = None
    available: bool | None = None
    copies: int | None = None
    translator: str | None = None
    publisher: Publisher | None = None
    tags: list[str] | None = None
