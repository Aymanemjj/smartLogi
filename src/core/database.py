from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from core.config import config
from typing import Annotated
from fastapi import Depends
from sqlalchemy.orm import Session
from fastapi import Request



engine = create_engine(config.DATABASE_URL)

session = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)

def get_db(request: Request):
    db = session()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()

        
DatabaseSession = Annotated[Session, Depends(get_db)]