from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.modules.auth.dependencies import get_current_user
from app.modules.auth.models import User, UserRole

from app.modules.ai.schemas import AIQuestion, AIResponse
from app.modules.ai.services_impl import AIServiceImpl

from app.modules.colis.repository import ColisRepository


router = APIRouter(
    prefix="/api/ai",
    tags=["AI Assistant"]
)


@router.post(
    "/colis/{colis_id}/ask",
    response_model=AIResponse
)
def ask_about_colis(
    colis_id: int,
    data: AIQuestion,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if current_user.role not in [
        UserRole.CLIENT,
        UserRole.LIVREUR,
        UserRole.GESTIONNAIRE
    ]:
        from fastapi import HTTPException
        raise HTTPException(
            status_code=403,
            detail="Access forbidden"
        )

    repository = ColisRepository(db)

    service = AIServiceImpl(repository)

    answer = service.ask_about_colis(
        colis_id=colis_id,
        question=data.question,
        user=current_user
    )

    return AIResponse(
        answer=answer,
        colis_id=colis_id
    )