NOTES = {
    "python": "Python is a programming language.",
    "oop": "OOP stands for Object-Oriented Programming.",
    "ai": "Artificial Intelligence enables machines to mimic human intelligence."
}


def search_notes(topic: str):

    topic = topic.lower()

    return NOTES.get(topic, "No notes available.")