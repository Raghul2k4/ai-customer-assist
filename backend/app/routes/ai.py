from fastapi import APIRouter
from app.models import AIQuestion, AIResponse
from app.services.ai_service import ask_ai

router = APIRouter(prefix="/ai", tags=["ai"])


@router.post("/ask", response_model=AIResponse)
async def ask_question(question: AIQuestion):
    return await ask_ai(question.question)
