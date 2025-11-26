from pydantic import BaseModel
from datetime import datetime

class ActivityCreate(BaseModel):
    activity: str

class ActivityResponse(BaseModel):
    id: int
    activity: str
    timestamp: datetime

    class Config:
        orm_mode = True
