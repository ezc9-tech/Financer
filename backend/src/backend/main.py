from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session
from db.connect_db import get_db

app = FastAPI()

@app.get("/")
def read_root(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT 1"))
    return {"db": result.scalar()}

