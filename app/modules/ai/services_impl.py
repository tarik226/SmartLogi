import json

from fastapi import HTTPException

from app.modules.auth.models import User, UserRole
from app.modules.ai.groq_client import (
    GroqClient,
    GroqUnavailableError
)
from app.modules.ai.prompts import SYSTEM_PROMPT
from app.modules.colis.repository import ColisRepository


class AIServiceImpl:

    def __init__(self,colis_repository):

        self.colis_repository = colis_repository
        self.groq_client = GroqClient()

    def ask_about_colis(
        self,
        colis_id: int,
        question: str,
        user: User
    ) -> str:

        context = self.get_colis_context(colis_id, user)

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": (
                    "Package context:\n"
                    + json.dumps(context, ensure_ascii=False)
                    + "\n\nUser question:\n"
                    + question
                )
            }
        ]

        try:
            return self.groq_client.generate_response(messages)

        except GroqUnavailableError:
            raise HTTPException(
                status_code=503,
                detail="AI service is temporarily unavailable"
            )


    def get_colis_context(self, colis_id: int, user: User) -> dict:

        colis = self.colis_repository.get_by_id(colis_id)

        if colis is None:
            raise HTTPException(
                status_code=404,
                detail="Package not found"
            )

        if user.role == UserRole.CLIENT:
            if colis.expediteur_id != user.client_expediteur_id:
                raise HTTPException(status_code=404, detail="Package not found")

        elif user.role == UserRole.LIVREUR:
            if colis.livreur_id != user.livreur_id:
                raise HTTPException(status_code=404, detail="Package not found")

        elif user.role != UserRole.GESTIONNAIRE:
            raise HTTPException(status_code=403, detail="Access forbidden")

        return {
            "numero_suivi": colis.NumeroSuivi,
            "description": colis.Description,
            "statut": colis.Status.value,
            "priorite": colis.Priorite.value,
            "ville_destination": colis.Villedestination,
            "historique": [
                {
                    "statut": history.statut.value,
                    "commentaire": history.commentaire
                }
                for history in colis.historique_livraison
            ]
        }