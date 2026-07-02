from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import Float
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy.sql import func

from database.db import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)

    student_id = Column(String, unique=True)

    name = Column(String)

    learning_style = Column(String)

    level = Column(String)

    created_at = Column(DateTime(timezone=True), server_default=func.now())


class QuizHistory(Base):
    __tablename__ = "quiz_history"

    id = Column(Integer, primary_key=True)

    student_id = Column(
        String,
        ForeignKey("students.student_id")
    )

    topic = Column(String)

    score = Column(Float)

    total_questions = Column(Integer)

    weak_topics = Column(Text)

    created_at = Column(DateTime(timezone=True), server_default=func.now())


class StudyPlan(Base):
    __tablename__ = "study_plans"

    id = Column(Integer, primary_key=True)

    student_id = Column(
        String,
        ForeignKey("students.student_id")
    )

    plan = Column(Text)

    created_at = Column(DateTime(timezone=True), server_default=func.now())


class ConversationMemory(Base):
    __tablename__ = "conversation_memory"

    id = Column(Integer, primary_key=True)

    student_id = Column(
        String,
        ForeignKey("students.student_id")
    )

    role = Column(String)

    message = Column(Text)

    created_at = Column(DateTime(timezone=True), server_default=func.now())