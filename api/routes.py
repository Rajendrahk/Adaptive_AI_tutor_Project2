from fastapi import APIRouter
from sqlalchemy import func

from api.schemas import (
    AskRequest,
    AskResponse,
    QuizRequest,
    StudyPlanRequest,
    ProgressResponse,
    SubmitQuizRequest,
)

from graph.workflow import build_graph
from database.db import SessionLocal
from database.models import QuizHistory

router = APIRouter()

graph = build_graph()

@router.post("/ask")
def ask_ai(request: AskRequest):

    state = {
        "student_id": request.student_id,
        "question": request.question,
        "intent": "",
        "answer": "",
        "level": "Beginner",
        "learning_style": "Visual",
        "history": "",
        "quiz_score": 0,
        "weak_topics": [],
        "study_plan": "",
        "feedback": "",
        "next_node": ""
    }

    try:
        print("Calling graph...")
        result = graph.invoke(state,
        config={
        "configurable": {
            "thread_id": request.student_id
            }
        }
        )
        print("Graph returned:", result)

        return {
            "student_id": request.student_id,
            "answer": result["answer"]
        }

    except Exception as e:
        import traceback
        traceback.print_exc()

        return {
            "error": str(e),
            "type": type(e).__name__
        }

@router.post("/quiz")
def generate_quiz(request: QuizRequest):

    try:
        state = {
            "student_id": request.student_id,
            "question": request.topic,
            "intent": "quiz",
            "answer": "",
            "level": "Beginner",
            "learning_style": "Visual",
            "history": "",
            "quiz_score": request.previous_score,
            "weak_topics": [],
            "study_plan": "",
            "feedback": "",
            "next_node": "quiz"
        }

        result = graph.invoke(
            state,
            config={
                "configurable": {
                    "thread_id": request.student_id
                }
            }
        )

        print("Graph Result:", result)

        return result["answer"]

    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"error": str(e)}

@router.post("/quiz/submit")
def submit_quiz(request: SubmitQuizRequest):

    db = SessionLocal()

    try:

        quiz = QuizHistory(
            student_id=request.student_id,
            topic=request.topic,
            score=request.score,
            total_questions=request.total_questions,
            weak_topics=",".join(request.weak_topics)
        )

        db.add(quiz)
        db.commit()

        return {
            "status": "success",
            "message": "Quiz saved successfully."
        }

    finally:
        db.close()
    
@router.post("/study-plan")
def study_plan(request: StudyPlanRequest):

    state = {
        "student_id": request.student_id,
        "question": request.topic,
        "intent": "planner",
        "answer": "",
        "level": "Beginner",
        "learning_style": "Visual",
        "history": "",
        "quiz_score": 0,
        "weak_topics": [],
        "study_plan": "",
        "feedback": "",
        "next_node": "planner"
    }

    try:
        result = graph.invoke(
            state,
            config={
                "configurable": {
                    "thread_id": request.student_id
                }
            }
        )
    except Exception:
        import traceback
        traceback.print_exc()
        raise

    return {
        "study_plan": result["answer"]
    }

@router.get("/progress/{student_id}",
            response_model=ProgressResponse)
def progress(student_id: str):

    db = SessionLocal()

    quizzes = (
        db.query(QuizHistory)
        .filter(
            QuizHistory.student_id == student_id
        )
        .all()
    )

    if not quizzes:

        return ProgressResponse(
            student_id=student_id,
            total_quizzes=0,
            average_score=0,
            weak_topics=[]
        )

    average = (
        db.query(func.avg(QuizHistory.score))
        .filter(
            QuizHistory.student_id == student_id
        )
        .scalar()
    )

    weak = []

    for q in quizzes:

        if q.weak_topics:

            weak.extend(
                q.weak_topics.split(",")
            )

    db.close()

    return ProgressResponse(
        student_id=student_id,
        total_quizzes=len(quizzes),
        average_score=round(average, 2),
        weak_topics=list(set(weak))
    )