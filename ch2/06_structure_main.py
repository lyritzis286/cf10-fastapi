from fastapi import FastAPI

app = FastAPI()
from routers.items import router as items_router

app.include_router(
    items_router,
    prefix="/api/v1",
)



"""routers/items.py"""
from fastapi import APIRouter

router = APIRouter(
    prefix="/items",
    tags=["items"],
    responses={404: {"description": "Not found"}}
)

@router.get("/",)
async def read_items(skip: int = 0, limit: int = 100):
    return{"skip": skip, "limit": limit}


@router.get("/{items_id}")
async def read_item(item_id: int):
    return {"item_id": item_id}