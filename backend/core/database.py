from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from core.config import settings
import os

# Garante pasta data/ se for SQLite local
if settings.database_url and settings.database_url.startswith("sqlite"):
    os.makedirs("data", exist_ok=True)


class Base(DeclarativeBase):
    pass


engine = create_engine(
    settings.database_url or "sqlite:///./data/tr4ction.db",
    connect_args={"check_same_thread": False} if "sqlite" in (settings.database_url or "") else {},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    from sqlalchemy.orm import Session
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()
