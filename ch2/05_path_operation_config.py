"""PathOperation"""

from fastapi import FastAPI, status

app = FastAPI()

@app.post(
    "/items/",
    status_code=status.HTTP_201_CREATED,
    tags=["items"],
    summary=""

)
async def create_item():
    return{"item": "item"}