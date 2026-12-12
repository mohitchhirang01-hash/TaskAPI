from datetime import datetime
import string

from pydantic import BaseModel, ConfigDict


class task(BaseModel):
    id: int
    name: str
    cdate: datetime
    xdate: datetime
    priority: str
    active: bool

