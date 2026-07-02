import requests

BASE_URL = "http://127.0.0.1:8000"


def ask_question(student_id, question):
    response = requests.post(
        f"{BASE_URL}/ask",
        json={
            "student_id": student_id,
            "question": question
        }
    )

    print("Status Code:", response.status_code)
    print("Response Text:", response.text)

    data = response.json()
    print(data)
    return data


def generate_quiz(student_id, topic, previous_score):

    response = requests.post(
        f"{BASE_URL}/quiz",
        json={
            "student_id": student_id,
            "topic": topic,
            "previous_score": previous_score
        }
    )

    print("Status Code:", response.status_code)
    print("Response Text:", response.text)

    response.raise_for_status()

    return response.json()


def study_plan(student_id, topic):
    response = requests.post(
        f"{BASE_URL}/study-plan",
        json={
            "student_id": student_id,
            "topic": topic
        }
    )
    return response.json()


def progress(student_id):
    response = requests.get(
        f"{BASE_URL}/progress/{student_id}"
    )
    return response.json()

def submit_quiz(
    student_id,
    topic,
    score,
    total_questions,
    weak_topics
):

    response = requests.post(
        f"{BASE_URL}/quiz/submit",
        json={
            "student_id": student_id,
            "topic": topic,
            "score": score,
            "total_questions": total_questions,
            "weak_topics": weak_topics
        }
    )

    response.raise_for_status()

    return response.json()