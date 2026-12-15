from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, func, text
from sqlalchemy.orm import relationship

from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, nullable=False)
    name = Column(String(100), nullable=False, unique=True, index=True)
    password = Column(String(255), nullable=False)
    is_admin = Column(Boolean, nullable=False, default=False, server_default=text("false"))
    joined = Column(DateTime(timezone=True), nullable=False, server_default=func.now())

    tasks = relationship(
        "Task",
        back_populates="user",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, nullable=False)
    user_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    name = Column(String(255), nullable=False)
    priority = Column(String(20), nullable=False, default="medium", server_default=text("'medium'"))
    active = Column(Boolean, nullable=False, default=True, server_default=text("true"))
    cdate = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    xdate = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    user = relationship("User", back_populates="tasks")




# from psycopg import Timestamp

# from .database import Base 
# from sqlalchemy import Column, Integer, String, Boolean, null 
# from sqlalchemy.sql.sqltypes import TIMESTAMP
# from sqlalchemy.sql.expression import text

# class Task(Base):
#     __tablename__ = "tasks"

#     id = Column(Integer, primary_key=True,nullable=False)
#     user_id = Column(Integer,nullable=False)
#     name = Column(String,nullable=False)
#     cdate = Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))
#     xdate = Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))
#     priority= Column(String,nullable=False)
#     active = Column(Boolean,nullable=False)

# class Users(Base):
#     __tablename__ = "users"
#     id = Column(Integer, primary_key=True, nullable=False)
#     name = Column(String,nullable=False)
#     joined = Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))
#     password = Column(String,nullable=False)

# class user_cred(Base):
#     __tablename__ = "user_cred"
#     id = Column(Integer,primary_key=True,nullable=False)
#     name = Column(String,nullable=False)
    