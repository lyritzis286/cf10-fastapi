
from fastapi import FastAPI, HTTPException, status
from fastapi_cli.cli  import app

app = FastAPI()

@app.get("/protected")
async def protected():
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                        detail="Not authenticated...",
                        headers={"WWW-Authenticate": "Bearer"})
