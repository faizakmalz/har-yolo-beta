from sqlalchemy.orm import Session
from models import ActivityLog
from schemas import ActivityCreate

def create_activity(db: Session, data: ActivityCreate):
    log = ActivityLog(activity=data.activity)
    db.add(log)
    db.commit()
    db.refresh(log)
    return log

def get_last_activity(db: Session):
    return db.query(ActivityLog).order_by(ActivityLog.id.desc()).first()

def get_logs(db: Session, limit: int = 50):
    return (
        db.query(ActivityLog)
        .order_by(ActivityLog.id.desc())
        .limit(limit)
        .all()
    )
