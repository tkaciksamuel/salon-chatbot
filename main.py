from uuid import UUID
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field
from fastapi import HTTPException
from openai import OpenAIError

from agent import create_chat_client
from session_manager import SessionManager

PROJECT_DIR = Path(__file__).resolve().parent
STATIC_DIR = PROJECT_DIR / "static"

app = FastAPI(
    title="Kat Edit Chatbot API",
    version="1.0.0"
)

session_manager = SessionManager()

app.mount(
    "/widget",
    StaticFiles(directory=PROJECT_DIR / "widget"),
    name="widget",
)


class ChatRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    session_id: UUID
    message: str = Field(min_length=1, max_length=1000)


class ChatResponse(BaseModel):
    reply: str


@app.get("/")
def demo():
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    session_id = str(request.session_id)

    chat_client = create_chat_client()

    chat_client.history = session_manager.get_history(session_id)

    try:
        reply = chat_client.send_message(request.message)
    except OpenAIError:
        raise HTTPException(
            status_code=502,
            detail="Nepodarilo sa získať odpoveď od AI asistenta."
        ) from None

    session_manager.save_exchange(
        session_id=session_id,
        user_message=request.message,
        assistant_message=reply
    )

    return ChatResponse(reply=reply)