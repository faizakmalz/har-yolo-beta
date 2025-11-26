from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from database import Base

class ActivityLog(Base):
    __tablename__ = "activity_logs"

    id = Column(Integer, primary_key=True, index=True)
    activity = Column(String, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
