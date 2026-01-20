from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from app.services.llm import stream_response

router = APIRouter()

@router.post("/chat")
def chat(prompt: str):
    return StreamingResponse(
        stream_response(prompt), #Chama o Ollama via HTTP (recebe tokens um por um)
        media_type="text/plain"
    )
