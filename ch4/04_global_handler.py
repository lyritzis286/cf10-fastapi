"""
Global Exception Handler
"""
from idlelib.debugobj_r import remote_object_tree_item

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"detail": str(exc)},
    )

@app.get("/crash")
async def crash():
    raise Exception("Something went wrong")