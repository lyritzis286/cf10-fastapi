"""
Custom Exception Handler
"""

from fastapi import FastAPI, status, HTTPException, status, Request
from fastapi.responses import JSONResponse

app= FastAPI()

class ItemNotFoundError(Exception):
    def __init__(self, item_id: int):
        self.item_id = item_id

@app.exception_handler(ItemNotFoundError)
async def item_not_found(request: Request, exc: ItemNotFoundError):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"detail": f'Item {exc.item_id} not found'}
    )

@app.get("/items/{item_id}")
async def read_item(item_id: int):
    if item_id == 0:
        raise ItemNotFoundError(item_id)
    return  {"item_id": item_id}

@app.get("/items/{item_id}/users/{user_id}")
async def read_item(item_id: int, user_id: int):
    if item_id == 0 or user_id == 0:
        raise ItemNotFoundError(item_id)
    return {
        "item_Id": item_id
    }