import json
import re

from ollama import Client

from config import OLLAMA_HOST, OLLAMA_MODEL
from utils.prompts import QUIZ_PROMPT
from utils.logger import logger

client = Client(host=OLLAMA_HOST)


def get_difficulty(score):
    if score >= 80:
        return "Hard"
    elif score >= 60:
        return "Medium"
    return "Easy"


def quiz_agent(state):

    try:

        difficulty = get_difficulty(
            state.get("quiz_score", 0)
        )

        prompt = QUIZ_PROMPT.format(
            difficulty=difficulty,
            topic=state["question"]
        )

        response = client.chat(
            model=OLLAMA_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        quiz_text = response["message"]["content"]

        print("\n===== OLLAMA RESPONSE =====")
        print(quiz_text)
        print("===========================\n")

        # Remove markdown code fences
        quiz_text = re.sub(r"```json", "", quiz_text)
        quiz_text = re.sub(r"```", "", quiz_text)
        quiz_text = quiz_text.strip()

        quiz_json = json.loads(quiz_text)

        state["answer"] = quiz_json

        logger.info("Quiz Agent completed successfully")

    except Exception as e:

        logger.exception("Quiz Agent Error")

        state["answer"] = {
            "error": str(e)
        }

    return state