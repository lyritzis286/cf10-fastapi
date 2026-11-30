
from fastapi import FastAPI, HTTPException, status

app = FastAPI()

@app.get("/items/{item_id}")
async def read_item(item_id: int):
    if item_id == 0:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail= "Item not found"
        )
    return {"item_id": item_id}