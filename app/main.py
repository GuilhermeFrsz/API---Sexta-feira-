from fastapi import FastAPI
from app.api.chat import router as chat_router

app = FastAPI(
    title="Sexta-feira",
    description="Assistente local inspirado em Tony Stark",
    version="0.1.0"
)

app.include_router(chat_router)
