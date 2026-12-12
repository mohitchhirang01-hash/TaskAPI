from psycopg import Timestamp

from .database import Base 
from sqlalchemy import Column, Integer, String, Boolean, null 
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import text

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True,nullable=False)
    name = Column(String,nullable=False)
    cdate = Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))
    xdate = Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))
    priority= Column(String,nullable=False)
    active = Column(Boolean,nullable=False)