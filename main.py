from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI()

@app.get('/')
def home():
    return {"message": "Salon chatbot backend is running"}

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(request: ChatRequest):
    return {"reply": f"You said: {request.message}"}

@app.get("/demo")
def demo():
    return FileResponse(Path(__file__).with_name("index.html"))