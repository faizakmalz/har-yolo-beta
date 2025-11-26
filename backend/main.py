from fastapi import FastAPI, Depends
from database import Base, engine, get_db
from sqlalchemy.orm import Session
from schemas import ActivityCreate, ActivityResponse
import crud
from fastapi.middleware.cors import CORSMiddleware
import models

Base.metadata.create_all(bind=engine)
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,          
    allow_credentials=True,
    allow_methods=["*"],            
    allow_headers=["*"],           
)

@app.get("/")
def root():
    return {"msg": "HAR Backend Running"}

# buat ambil dr YOLO
@app.post("/api/report", response_model=ActivityResponse)
def report_activity(data: ActivityCreate, db: Session = Depends(get_db)):
    return crud.create_activity(db, data)

# buat ambil akvts terbaru
@app.get("/api/live", response_model=ActivityResponse | dict)
def get_latest(db: Session = Depends(get_db)):
    last = crud.get_last_activity(db)
    if last:
        return last
    return {"activity": None, "timestamp": None}

# buat ambil log
@app.get("/api/logs")
def get_logs(limit: int = 50, db: Session = Depends(get_db)):
    return crud.get_logs(db, limit)
