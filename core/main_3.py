
from fastapi import FastAPI, Query
from typing import Optional

app = FastAPI()

@app.get("/items/")
async def read_items(
    q: Optional[str] = Query(
        None,
        title="Query string",
        description="Search query for items",
        alias="item-query",
        min_length=3,
        max_length=50,
        pattern="^fixedquery",
        deprecated=True,
        examples=["fixedquery"]
    ),

    tags: list[str] = Query(
        default=[],
        title="Tags",
        description="List of tags to filter the items",
        alias="item-tags",
        min_length=1,
        max_length=10,
        examples=[["electronics", "furniture"]]
    ),

    page: int = Query(
        1,
        title="page number",
        description="The page number of pagination",
        ge=1,
        le=100
    ),

    size: int = Query(
        10,
        title="page size",
        description="Number of items per page",
        ge=1,
        le=100
    )
):
    return {
        "q": q,
        "tags": tags,
        "page": page,
        "size": size
    }
