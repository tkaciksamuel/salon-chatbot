from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def demo():
    return FileResponse(Path(__file__).with_name("index.html"))

@app.post("/chat")
def chat(request: ChatRequest):
    return {"reply": f"You said: {request.message}"}

