from fastapi import FastAPI
from pydantic import BaseModel

from agent.hr_agent import HRAgent

app = FastAPI()

agent = HRAgent()


class ChatRequest(BaseModel):
    question: str


@app.get("/")
def root():
    return {
        "message": "Enterprise HR AI Agent Running 🚀"
    }


@app.post("/chat")
def chat(request: ChatRequest):

    answer = agent.ask(request.question)

    return {
        "question": request.question,
        "answer": answer
    }