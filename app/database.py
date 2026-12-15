from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import declarative_base

from .config import DATABASE_URL, to_psycopg_url

engine = create_async_engine(
    to_psycopg_url(DATABASE_URL),
    echo=False,
    pool_pre_ping=True,
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
)

Base = declarative_base()


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session


async def check_db_connection() -> bool:
    try:
        async with engine.connect() as connection:
            await connection.execute(text("SELECT 1"))
        print("Database connected successfully")
        return True
    except Exception as error:
        print("Database connection failed:", error)
        return False






# from sqlalchemy import create_engine ,text
# from sqlalchemy.orm import sessionmaker , declarative_base
# from dotenv import load_dotenv
# import os

# load_dotenv()
# DATABASE_URL = os.getenv("SQLALCHEMY")
# if not DATABASE_URL:
#     raise ValueError("SQLALCHEMY environment variable is missing")


# engine = create_engine(DATABASE_URL)

# def check_db_connection():
#     try:
#         with engine.connect() as connection:
#             connection.execute(text("SELECT 1"))
#         print("Database connected successfully")
#         return True

#     except Exception as error:
#         print("Database connection failed:", error)
#         return False

# SessionLocal = sessionmaker(autocommit=False ,autoflush=False ,bind=engine)

# Base = declarative_base()

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()