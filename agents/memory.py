import json

from database.db import SessionLocal
from memory.memory_manager import MemoryManager


def memory_agent(state):

    db = SessionLocal()

    try:

        manager = MemoryManager(db)

        manager.save(
            student_id=state["student_id"],
            role="user",
            message=state["question"]
        )

        answer = state["answer"]

        # Convert dict/list to JSON string before saving
        if isinstance(answer, (dict, list)):
            answer = json.dumps(answer)

        manager.save(
            student_id=state["student_id"],
            role="assistant",
            message=answer
        )

    finally:
        db.close()

    return state