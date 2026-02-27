from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import OperationalError
import time

from database import SessionLocal, engine, Base
from services.ingestion import fetch_all, upsert
from models.customer import Customer

app = FastAPI()


def wait_for_db():
    for i in range(20):
        try:
            engine.connect()
            print("DB ready")
            return
        except OperationalError:
            print("Waiting for DB...")
            time.sleep(2)
    raise RuntimeError("Database never became ready")


@app.on_event("startup")
def startup():
    wait_for_db()
    Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/api/ingest")
def ingest(db: Session = Depends(get_db)):
    data = fetch_all()
    processed = upsert(db, data)
    return {"status": "success", "records_processed": processed}


@app.get("/api/customers")
def list_customers(page: int = 1, limit: int = 10, db: Session = Depends(get_db)):
    offset = (page - 1) * limit
    return db.query(Customer).offset(offset).limit(limit).all()


@app.get("/api/customers/{cid}")
def single(cid: str, db: Session = Depends(get_db)):
    obj = db.get(Customer, cid)
    if not obj:
        raise HTTPException(404)
    return obj