from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

from config import DATABASE_URL


# -------------------------------------------------
# Database Engine
# -------------------------------------------------

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    echo=False
)


# -------------------------------------------------
# Session Factory
# -------------------------------------------------

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# -------------------------------------------------
# Base Class
# -------------------------------------------------

Base = declarative_base()


# -------------------------------------------------
# Dependency for FastAPI
# -------------------------------------------------

def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# -------------------------------------------------
# Initialize Database
# -------------------------------------------------

def initialize_database():
    """
    Create all database tables.
    """

    # Import models here to avoid circular imports
    from database.models import (
        Student,
        QuizHistory,
        StudyPlan,
        ConversationMemory
    )

    Base.metadata.create_all(bind=engine)

    print("Database initialized successfully.")