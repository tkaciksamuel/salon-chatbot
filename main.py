from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

PROJECT_DIR = Path(__file__).resolve().parent
STATIC_DIR = PROJECT_DIR / "static"

app = FastAPI()

app.mount(
    "/widget",
    StaticFiles(directory=PROJECT_DIR / "widget"),
    name="widget",
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def demo():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/kosik")
def basket_page():
    return FileResponse(STATIC_DIR / "kosik.html")


@app.post("/chat")
def chat(request: ChatRequest):
    return {"reply": f"You said: {request.message}"}

