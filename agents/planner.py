from ollama import Client

from config import OLLAMA_HOST, OLLAMA_MODEL
from utils.prompts import PLAN_PROMPT
from utils.logger import logger

client = Client(host=OLLAMA_HOST)


def planner_agent(state):
    try:
        prompt = PLAN_PROMPT.format(
            level=state.get("level", "Beginner"),
            weak_topics=", ".join(state.get("weak_topics", [])),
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

        state["answer"] = response["message"]["content"]

        logger.info("Planner Agent completed successfully")

    except Exception as e:
        logger.exception("Planner Agent Error")
        state["answer"] = f"Error: {str(e)}"

    return state