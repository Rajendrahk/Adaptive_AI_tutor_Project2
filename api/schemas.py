from pydantic import BaseModel


# ---------------------------------
# Ask AI
# ---------------------------------

class AskRequest(BaseModel):
    student_id: str
    question: str


class AskResponse(BaseModel):
    student_id: str
    answer: str


# ---------------------------------
# Generate Quiz
# ---------------------------------

class QuizRequest(BaseModel):
    student_id: str
    topic: str
    previous_score: int


# ---------------------------------
# Submit Quiz
# ---------------------------------

class SubmitQuizRequest(BaseModel):
    student_id: str
    topic: str
    score: float
    total_questions: int
    weak_topics: list[str] = []


# ---------------------------------
# Study Plan
# ---------------------------------

class StudyPlanRequest(BaseModel):
    student_id: str
    topic: str


# ---------------------------------
# Progress
# ---------------------------------

class ProgressResponse(BaseModel):
    student_id: str
    total_quizzes: int
    average_score: float
    weak_topics: list[str]