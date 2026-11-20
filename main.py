from fastapi import FastAPI
from pydantic import BaseModel
import ollama 

app = FastAPI()

class ChatRequest(BaseModel):
    message:str

@app.get("/") # this is the location find it at the end its the path http://127.0.0.1:8000 (base) /
def get_status(): 
    return {"message":"Welcome"}

@app.get("/health")
def get_health():
    print("health endpoint reached")
    return {"health":"good"}

@app.post("/chat")
def chat(request: ChatRequest):
    chat_responses = ollama.chat(
        model = "qwen3:1.7b",
        messages = [{"role" : "user", "content" : request.message}]
    )
    return {"response": chat_responses.message.content}