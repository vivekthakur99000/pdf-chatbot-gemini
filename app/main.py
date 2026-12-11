from fastapi import FastAPI
from pydantic import BaseModel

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


@app.get("/hello/{name}")
def hello(name: str, shout: bool = False):
    greeting = f"Hello, {name}"
    return {"greeting": greeting.upper() if shout else greeting}


class NoteIn(BaseModel):
    title: str
    content: str = ""


@app.post("/notes", status_code=201)
def create_note(note: NoteIn):
    return {"received": note.title, "length": len(note.content)}
