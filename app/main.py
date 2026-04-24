"""FastAPI backend for the Arabic AI Agent."""

import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.agent import ArabicAgent

load_dotenv()

app = FastAPI(
    title="Arabic AI Agent",
    description="Bilingual AI chatbot with function calling capabilities",
    version="1.0.0",
)

api_key = os.getenv("OPENAI_API_KEY", "")
agent = ArabicAgent(api_key=api_key)


class ChatRequest(BaseModel):
    message: str


class ToolCallInfo(BaseModel):
    tool: str
    args: dict
    result: str


class ChatResponse(BaseModel):
    response: str
    tool_calls: list[ToolCallInfo]


@app.get("/")
def root():
    return {"status": "running", "project": "Arabic AI Agent"}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    if not api_key:
        raise HTTPException(500, "OPENAI_API_KEY not configured")
    if not req.message.strip():
        raise HTTPException(400, "Message cannot be empty")
    try:
        result = agent.chat(req.message)
        return ChatResponse(**result)
    except Exception as e:
        raise HTTPException(500, str(e))


@app.post("/reset")
def reset():
    agent.reset()
    return {"status": "conversation reset"}
