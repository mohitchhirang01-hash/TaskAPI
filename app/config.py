import os

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("SQLALCHEMY")
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))

if not DATABASE_URL:
    raise ValueError("SQLALCHEMY environment variable is missing")
if not SECRET_KEY:
    raise ValueError("SECRET_KEY is missing")


def to_psycopg_url(url: str) -> str:
    """Normalize a PostgreSQL URL to the psycopg 3 driver.

    SQLAlchemy's ``postgresql+psycopg`` dialect works for both
    sync (Alembic) and async (application) engines.
    """
    if url.startswith("postgresql+psycopg://"):
        return url
    if url.startswith("postgresql+psycopg2://"):
        return "postgresql+psycopg://" + url[len("postgresql+psycopg2://"):]
    if url.startswith("postgresql://"):
        return "postgresql+psycopg://" + url[len("postgresql://"):]
    if url.startswith("postgres://"):
        return "postgresql+psycopg://" + url[len("postgres://"):]
    return url