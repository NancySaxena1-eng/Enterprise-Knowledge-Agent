from fastapi import APIRouter

from app.models.schemas import ChatRequest, ChatResponse
from app.services.rag_agent import RAGAgent


router = APIRouter(
    prefix="/api"
)

rag_agent = RAGAgent()


@router.post(
    "/chat",
    response_model=ChatResponse
)
async def chat(request: ChatRequest):

    answer = await rag_agent.ask(
        request.question
    )

    return ChatResponse(
        answer=answer
    )