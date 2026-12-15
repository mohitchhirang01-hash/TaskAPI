from contextlib import asynccontextmanager

from fastapi import FastAPI

from . import auth, models  # noqa: F401  (import models so relationships resolve)
from .database import check_db_connection
from .routers import task, user


@asynccontextmanager
async def lifespan(app: FastAPI):
    await check_db_connection()
    yield


app = FastAPI(
    title="Task API",
    version="1.0.0",
    description="Task management API with JWT authentication and role-based access control.",
    lifespan=lifespan,
)

app.include_router(auth.router)
app.include_router(task.router)
app.include_router(user.router)


@app.get("/", tags=["Health"])
async def root():
    return {"message": "Task API is running"}

@app.get("/health", tags=["Health"])
async def health():
    return {"status": "ok"}


# from fastapi import FastAPI
# from .database import check_db_connection,engine
# from . import models

# app = FastAPI()


# from .routers import task,user
# from . import auth

# @app.on_event("startup")
# async def startup():
#     check_db_connection()

# # models.Base.metadata.create_all(bind=engine)



# app.include_router(task.router)
# app.include_router(user.router)
# app.include_router(auth.router)


# @app.get("/")
# async def root():
#     return {"message": "Hello World"}
# # this is rahul

