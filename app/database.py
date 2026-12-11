from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.config import settings

# SQLite only: allow use from several threads (FastAPI runs plain `def` routes in a threadpool)
connect_args = {"check_same_thread": False} if settings.database_url.startswith(
    "sqlite") else {}

engine = create_engine(
    settings.database_url,
    connect_args=connect_args,
    pool_pre_ping=True,  # test a connection before using it, so stale ones don't crash requests
)

SessionLocal = sessionmaker(
    bind=engine, autoflush=False, expire_on_commit=False)


class Base(DeclarativeBase):
    """Every model in models.py will inherit from this."""


def get_db():
    db = SessionLocal()
    try:
        yield db      # the route runs here
    finally:
        db.close()    # always runs, even if the route raised an error
