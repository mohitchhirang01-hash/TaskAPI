from fastapi import FastAPI
from .database import check_db_connection

app = FastAPI()


from .routers import task

@app.on_event("startup")
async def startup():
    check_db_connection()

app.include_router(task.router)


@app.get("/")
async def root():
    return {"message": "Hello World"}
# this is rahul

