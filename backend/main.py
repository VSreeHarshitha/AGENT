from fastapi import FastAPI
from pydantic import BaseModel

from backend.agent import run_agent
from backend.chains import chat_chain


# Create FastAPI application
app = FastAPI()


# Request structure
class ChatRequest(BaseModel):
    message: str
    conversation_id: str = "default"


# Home endpoint
@app.get("/")
def home():
    return {"message": "AI Agent is running!"}


# 1. LCEL Chain Endpoint
@app.post("/chain-chat")
async def chain_chat(request: ChatRequest):

    response = chat_chain.invoke({
        "question": request.message
    })

    return {
        "response": response
    }


# 2. AI Agent Endpoint
@app.post("/chat")
async def chat(request: ChatRequest):

    response = await run_agent(
        request.message,
        thread_id=request.conversation_id
    )

    return {
        "response": response,
        "conversation_id": request.conversation_id
    }