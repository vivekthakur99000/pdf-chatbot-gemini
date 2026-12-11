from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database import get_db

from app.config import settings

app = FastAPI(title=settings.app_name, debug=settings.debug)


@app.get("/")
def home():
    return {"message": "Hello from FastAPI"}


@app.get("/config-check")
def config_check():
    # Never return secret_key! Only safe values.
    return {
        "app_name": settings.app_name,
        "debug": settings.debug,
        "db_is_sqlite": settings.database_url.startswith("sqlite"),
    }


@app.get("/db-check")
def db_check(db: Session = Depends(get_db)):
    return {"db": db.execute(text("SELECT 1")).scalar()}
