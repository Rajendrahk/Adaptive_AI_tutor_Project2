from ollama import Client

from utils.prompts import TUTOR_PROMPT
from utils.logger import logger

from config import OLLAMA_HOST
from config import OLLAMA_MODEL

client = Client(host=OLLAMA_HOST)


def tutor_agent(state):

    try:
        prompt = TUTOR_PROMPT.format(
            level=state.get("level", "Beginner"),
            style=state.get("learning_style", "Visual"),
            history=state.get("history", ""),
            question=state["question"]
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

        state["answer"] = response["message"]["content"]

        logger.info("Tutor Agent completed successfully")

    except Exception as e:
        logger.exception("Tutor Agent Error")
        state["answer"] = f"Error: {str(e)}"

    return state

