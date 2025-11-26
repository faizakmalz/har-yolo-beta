from database import SessionLocal
from models import ActivityLog
from datetime import datetime, timedelta

db = SessionLocal()

dummy = [
    ("bekerja", datetime.utcnow() - timedelta(minutes=5)),
    ("berdiri", datetime.utcnow() - timedelta(minutes=3)),
    ("istirahat", datetime.utcnow() - timedelta(minutes=1)),
    ("bekerja", datetime.utcnow()),
    ("berdiri", datetime.utcnow() - timedelta(minutes=5)),
    ("berdiri", datetime.utcnow() - timedelta(minutes=3)),
    ("istirahat", datetime.utcnow() - timedelta(minutes=1)),
    ("isirahat", datetime.utcnow()),
    ("bekerja", datetime.utcnow() - timedelta(minutes=5)),
    ("berdiri", datetime.utcnow() - timedelta(minutes=3)),
    ("bekerja", datetime.utcnow() - timedelta(minutes=1)),
    ("bekerja", datetime.utcnow()),
]

for activity, ts in dummy:
    db_obj = ActivityLog(activity=activity, timestamp=ts)
    db.add(db_obj)

db.commit()
print("seed awal")
