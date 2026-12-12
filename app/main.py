from fastapi import FastAPI
from .database import check_db_connection,engine
from . import models

app = FastAPI()


from .routers import task

@app.on_event("startup")
async def startup():
    check_db_connection()

models.Base.metadata.create_all(bind=engine)



app.include_router(task.router)


@app.get("/")
async def root():
    return {"message": "Hello World"}
# this is rahul

