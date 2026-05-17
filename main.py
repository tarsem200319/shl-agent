from fastapi import FastAPI
from models import ChatRequest
from agent import generate_reply

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/chat")
def chat(request: ChatRequest):
    return generate_reply(request.messages)