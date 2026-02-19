from pydantic import BaseModel, Field
from typing import List


class MediaBase(BaseModel):
    id: int
    title: str = Field(..., min_length=1, max_length=150)
    genre: str
    year: int
    rating: float


class Book(MediaBase):
    author: str


class Movie(MediaBase):
    director: str


class Series(MediaBase):
    seasons: int


class PaginatedResponse(BaseModel):
    page: int
    page_size: int
    total: int
    items: List[MediaBase]
