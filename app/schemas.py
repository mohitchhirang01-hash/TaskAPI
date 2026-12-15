from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Priority = Literal["low", "medium", "high"]



class TaskCreate(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    priority: Priority = "medium"
    active: bool = True


class TaskUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=255)
    priority: Priority | None = None
    active: bool | None = None


class TaskRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    name: str
    priority: Priority
    active: bool
    cdate: datetime
    xdate: datetime



class UserCreate(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    password: str = Field(min_length=6, max_length=72)


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    is_admin: bool
    joined: datetime



class Token(BaseModel):
    access_token: str
    token_type: Literal["bearer"] = "bearer"


class TokenData(BaseModel):
    id: int | None = None





# from datetime import datetime
# import string

# from pydantic import BaseModel, ConfigDict


# class task(BaseModel):
#     id: int
#     name: str
#     cdate: datetime
#     xdate: datetime
#     priority: str
#     active: bool

# class user(BaseModel):
#     id: int
#     name: str
#     password:str
#     joined:datetime

# class userdata(BaseModel):
#     id: int
#     name: str
#     joined:datetime

# class userin(BaseModel):
#     id:int
#     password:str

# class token(BaseModel):
#     access_token:str
#     token_type:str

# class TokenData(BaseModel):
#     id: int