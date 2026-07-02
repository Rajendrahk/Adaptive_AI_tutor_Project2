from fastapi import FastAPI

from api.routes import router

app = FastAPI(
    title="AdaptiveAI Tutor",
    version="1.0.0",
    description="Personalized AI Tutor using LangGraph + Ollama"
)

app.include_router(router)


@app.get("/")
def home():

    return {
        "message": "AdaptiveAI Tutor API"
    }


@app.get("/health")
def health():

    return {
        "status": "running"
    }