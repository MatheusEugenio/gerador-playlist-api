from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models.models import Base

from app.core.config import get_settings

engine = create_engine(get_settings().DB_URL)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
)

def create_tables():
    Base.metadata.create_all(bind=engine)

def get_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()