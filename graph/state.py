from typing import TypedDict


class TutorState(TypedDict):

    student_id: str

    question: str

    answer: str

    intent: str

    level: str

    learning_style: str

    history: str

    quiz_score: float

    weak_topics: list[str]

    study_plan: str

    feedback: str

    next_node: str