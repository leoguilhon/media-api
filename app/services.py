import json
from pathlib import Path
from typing import List, Optional

from typing import Literal, Optional
from .models import MediaBase

BASE_PATH = Path(__file__).parent / "data"
SortBy = Literal["rating", "year", "title"]
Order = Literal["asc", "desc"]

def get_status():
    return {
        "status": "ok",
        "service": "Media Catalog API",
        "version": "1.0.0"
    }


def load_data(filename: str):
    try:
        with open(BASE_PATH / filename, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def sort_data(data: list[dict], sort: Optional[str] = None, order: str = "desc"):
    if not sort:
        return data

    sort = sort.lower().strip()
    reverse = (order or "desc").lower().strip() != "asc"

    if sort == "rating":
        return sorted(data, key=lambda x: float(x.get("rating", 0)), reverse=reverse)

    if sort == "year":
        return sorted(data, key=lambda x: int(x.get("year", 0)), reverse=reverse)

    if sort == "title":
        return sorted(data, key=lambda x: str(x.get("title", "")).lower(), reverse=reverse)

    # sort desconhecido -> não ordena (ou você pode levantar erro)
    return data


def filter_data(
    data: List[dict],
    search: Optional[str] = None,
    genre: Optional[str] = None,
    year: Optional[int] = None,
    rating_min: Optional[float] = None,
):
    result = data

    if search:
        result = [
            item for item in result
            if search.lower() in item["title"].lower()
        ]

    if genre:
        result = [
            item for item in result
            if item.get("genre", "").lower() == genre.lower()
        ]

    if year:
        result = [
            item for item in result
            if item.get("year") == year
        ]

    if rating_min:
        result = [
            item for item in result
            if item.get("rating", 0) >= rating_min
        ]

    return result


def paginate(data: List[dict], page: int, page_size: int):
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "page": page,
        "page_size": page_size,
        "total": len(data),
        "items": data[start:end],
    }

