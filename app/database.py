from sqlalchemy import create_engine ,text
from sqlalchemy.orm import sessionmaker , declarative_base
from dotenv import load_dotenv
import os

load_dotenv()
DATABASE_URL = os.getenv("SQLALCHEMY")
if not DATABASE_URL:
    raise ValueError("SQLALCHEMY environment variable is missing")


engine = create_engine(DATABASE_URL)

def check_db_connection():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        print("Database connected successfully")
        return True

    except Exception as error:
        print("Database connection failed:", error)
        return False

SessionLocal = sessionmaker(autocommit=False ,autoflush=False ,bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()