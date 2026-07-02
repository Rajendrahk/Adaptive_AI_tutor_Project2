from sqlalchemy.orm import Session

from database.models import ConversationMemory


class MemoryManager:

    def __init__(self, db: Session):

        self.db = db

    def save(self, student_id, role, message):

        memory = ConversationMemory(
            student_id=student_id,
            role=role,
            message=message
        )

        self.db.add(memory)
        self.db.commit()

    def history(self, student_id):

        rows = (
            self.db.query(ConversationMemory)
            .filter(
                ConversationMemory.student_id == student_id
            )
            .order_by(
                ConversationMemory.created_at.desc()
            )
            .limit(10)
            .all()
        )

        rows.reverse()

        return "\n".join(
            f"{r.role}: {r.message}"
            for r in rows
        )