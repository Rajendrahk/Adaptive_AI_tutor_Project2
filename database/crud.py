from sqlalchemy.orm import Session
from sqlalchemy import desc

from database.models import (
    Student,
    QuizHistory,
    StudyPlan,
    ConversationMemory
)


# =====================================================
# Student CRUD
# =====================================================

def create_student(
    db: Session,
    student_id: str,
    name: str,
    learning_style: str = "Visual",
    level: str = "Beginner"
):
    """
    Create a new student.
    """

    existing = (
        db.query(Student)
        .filter(Student.student_id == student_id)
        .first()
    )

    if existing:
        return existing

    student = Student(
        student_id=student_id,
        name=name,
        learning_style=learning_style,
        level=level
    )

    db.add(student)
    db.commit()
    db.refresh(student)

    return student


def get_student(
    db: Session,
    student_id: str
):
    return (
        db.query(Student)
        .filter(Student.student_id == student_id)
        .first()
    )


def get_all_students(db: Session):
    return db.query(Student).all()


def update_student(
    db: Session,
    student_id: str,
    learning_style: str = None,
    level: str = None
):
    student = get_student(db, student_id)

    if student is None:
        return None

    if learning_style:
        student.learning_style = learning_style

    if level:
        student.level = level

    db.commit()
    db.refresh(student)

    return student


def delete_student(
    db: Session,
    student_id: str
):
    student = get_student(db, student_id)

    if student is None:
        return False

    db.delete(student)
    db.commit()

    return True


# =====================================================
# Quiz CRUD
# =====================================================

def save_quiz(
    db: Session,
    student_id: str,
    topic: str,
    score: float,
    total_questions: int,
    weak_topics: str
):
    quiz = QuizHistory(
        student_id=student_id,
        topic=topic,
        score=score,
        total_questions=total_questions,
        weak_topics=weak_topics
    )

    db.add(quiz)
    db.commit()
    db.refresh(quiz)

    return quiz


def get_quiz_history(
    db: Session,
    student_id: str
):
    return (
        db.query(QuizHistory)
        .filter(QuizHistory.student_id == student_id)
        .order_by(desc(QuizHistory.created_at))
        .all()
    )


def get_latest_quiz(
    db: Session,
    student_id: str
):
    return (
        db.query(QuizHistory)
        .filter(QuizHistory.student_id == student_id)
        .order_by(desc(QuizHistory.created_at))
        .first()
    )


# =====================================================
# Study Plan CRUD
# =====================================================

def save_plan(
    db: Session,
    student_id: str,
    plan: str
):
    study_plan = StudyPlan(
        student_id=student_id,
        plan=plan
    )

    db.add(study_plan)
    db.commit()
    db.refresh(study_plan)

    return study_plan


def get_latest_plan(
    db: Session,
    student_id: str
):
    return (
        db.query(StudyPlan)
        .filter(StudyPlan.student_id == student_id)
        .order_by(desc(StudyPlan.created_at))
        .first()
    )


# =====================================================
# Conversation Memory CRUD
# =====================================================

def save_message(
    db: Session,
    student_id: str,
    role: str,
    message: str
):
    memory = ConversationMemory(
        student_id=student_id,
        role=role,
        message=message
    )

    db.add(memory)
    db.commit()
    db.refresh(memory)

    return memory


def get_conversation_history(
    db: Session,
    student_id: str,
    limit: int = 20
):
    rows = (
        db.query(ConversationMemory)
        .filter(
            ConversationMemory.student_id == student_id
        )
        .order_by(desc(ConversationMemory.created_at))
        .limit(limit)
        .all()
    )

    rows.reverse()

    return rows


def clear_conversation(
    db: Session,
    student_id: str
):
    (
        db.query(ConversationMemory)
        .filter(
            ConversationMemory.student_id == student_id
        )
        .delete()
    )

    db.commit()

    return True


# =====================================================
# Analytics
# =====================================================

def get_average_score(
    db: Session,
    student_id: str
):
    quizzes = get_quiz_history(db, student_id)

    if not quizzes:
        return 0

    total = sum(q.score for q in quizzes)

    return round(total / len(quizzes), 2)


def get_weak_topics(
    db: Session,
    student_id: str
):
    quizzes = get_quiz_history(db, student_id)

    topics = []

    for quiz in quizzes:

        if quiz.weak_topics:

            topics.extend(
                quiz.weak_topics.split(",")
            )

    return sorted(set(topic.strip() for topic in topics if topic.strip()))