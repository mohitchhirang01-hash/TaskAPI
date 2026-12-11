from fastapi import FastAPI

app = FastAPI()

from .routers import task

app.include_router(task.router)


@app.get("/")
async def root():
    return {"message": "Hello World"}
# this is rahul

