
from fastapi import HTTPException, status

from app.modules.destinataires.service import DestinataireService
from app.modules.destinataires.repository import DestinataireRepository
from app.modules.destinataires.mapper import DestinataireMapper
from app.modules.destinataires.schemas import (
    DestinataireCreate,
    DestinataireUpdate,
    DestinataireResponse
)


class DestinataireServiceImpl(DestinataireService):

    def __init__(self, db):
        self.repository = DestinataireRepository(db)

    def _get_destinataire_or_404(self, destinataire_id: int):
        destinataire = self.repository.get_by_id(destinataire_id)

        if destinataire is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Destinataire not found"
            )

        return destinataire

    def create_destinataire(
        self, data: DestinataireCreate
    ) -> DestinataireResponse:

        destinataire = DestinataireMapper.to_model(data)
        created = self.repository.create(destinataire)

        return DestinataireResponse.model_validate(created)

    def get_destinataires(
        self, skip: int = 0, limit: int = 100
    ) -> list[DestinataireResponse]:

        destinataires = self.repository.get_all(skip, limit)

        return [
            DestinataireResponse.model_validate(d)
            for d in destinataires
        ]

    def get_destinataire(
        self, destinataire_id: int
    ) -> DestinataireResponse:

        destinataire = self._get_destinataire_or_404(destinataire_id)

        return DestinataireResponse.model_validate(destinataire)

    def update_destinataire(
        self,
        destinataire_id: int,
        data: DestinataireUpdate
    ) -> DestinataireResponse:

        destinataire = self._get_destinataire_or_404(destinataire_id)

        destinataire.nom = data.nom
        destinataire.prenom = data.prenom
        destinataire.email = data.email
        destinataire.telephone = data.telephone
        destinataire.adresse = data.adresse

        updated = self.repository.update(destinataire)

        return DestinataireResponse.model_validate(updated)

    def delete_destinataire(self, destinataire_id: int) -> None:

        destinataire = self._get_destinataire_or_404(destinataire_id)

        self.repository.delete(destinataire)
