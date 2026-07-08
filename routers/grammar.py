from fastapi import APIRouter
from models.grammar_models import GrammarRequest, GrammarResponse
from services.ai_service import correct_grammar

router = APIRouter(prefix="/grammar", tags=["Grammar"])

@router.get("/")
def grammar_home():
    return {"message":"Grammar router is working!"}

@router.post(
        "/check",
        response_model=GrammarResponse
)
def check_grammar_endpoint(grammar_request: GrammarRequest):
    corrected_text = correct_grammar(grammar_request.text)

    return GrammarResponse(
        corrected_text=corrected_text
    )

