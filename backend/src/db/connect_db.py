from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# This is the DB API for asynch database for postgres: psycopg
engine = create_engine("sqlite:///./financer.db", echo=True)

SessionLocal = sessionmaker(engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()