from fastapi import FastAPI, Query
from typing import Optional

from .services import load_data, filter_data, paginate, get_status, sort_data

app = FastAPI(
    title="Media Catalog API",
    version="1.0.0",
    description="Simple media catalog API using JSON files (no database)"
)


@app.get("/")
def root():
    return get_status()


@app.get("/books")
def get_books(
    search: Optional[str] = None,
    genre: Optional[str] = None,
    year: Optional[int] = None,
    rating_min: Optional[float] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=50),
    sort: Optional[str] = None,
    order: str = Query("desc", pattern="^(asc|desc)$"),
):
    data = load_data("books.json")
    filtered = filter_data(data, search, genre, year, rating_min)
    sorted_data = sort_data(filtered, sort=sort, order=order)
    return paginate(sorted_data, page, page_size)


@app.get("/movies")
def get_movies(
    search: Optional[str] = None,
    genre: Optional[str] = None,
    year: Optional[int] = None,
    rating_min: Optional[float] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=50),
    sort: Optional[str] = None,
    order: str = Query("desc", pattern="^(asc|desc)$"),
):
    data = load_data("movies.json")
    filtered = filter_data(data, search, genre, year, rating_min)
    sorted_data = sort_data(filtered, sort=sort, order=order)
    return paginate(sorted_data, page, page_size)


@app.get("/series")
def get_series(
    search: Optional[str] = None,
    genre: Optional[str] = None,
    year: Optional[int] = None,
    rating_min: Optional[float] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=50),
    sort: Optional[str] = None,
    order: str = Query("desc", pattern="^(asc|desc)$"),
):
    data = load_data("series.json")
    filtered = filter_data(data, search, genre, year, rating_min)
    sorted_data = sort_data(filtered, sort=sort, order=order)
    return paginate(sorted_data, page, page_size)
