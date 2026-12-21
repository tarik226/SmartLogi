
from fastapi import HTTPException, status

from app.modules.Historique.service import HistoriqueLivraisonService
from app.modules.Historique.repository import HistoriqueLivraisonRepository
from app.modules.Historique.mapper import HistoriqueLivraisonMapper
from app.modules.Historique.schemas import (
    HistoriqueLivraisonCreate,
    HistoriqueLivraisonResponse
)

from app.modules.colis.repository import ColisRepository


class HistoriqueLivraisonServiceImpl(HistoriqueLivraisonService):

    def __init__(self, db):
        self.db = db
        self.repository = HistoriqueLivraisonRepository(db)
        self.colis_repository = ColisRepository(db)

    def create_historique(
        self,
        colis_id: int,
        data: HistoriqueLivraisonCreate
    ) -> HistoriqueLivraisonResponse:

        colis = self.colis_repository.get_by_id(colis_id)

        if colis is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Colis not found"
            )

        if colis.status == data.status:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="The package already has this status"
            )

        historique = HistoriqueLivraisonMapper.to_model(
            data,
            colis_id
        )

        try:
            colis.status = data.status
            self.db.add(historique)
            self.db.commit()
            self.db.refresh(historique)

            return HistoriqueLivraisonResponse.model_validate(historique)

        except Exception:
            self.db.rollback()
            raise

    def get_historique_by_colis(
        self,
        colis_id: int
    ) -> list[HistoriqueLivraisonResponse]:

        colis = self.colis_repository.get_by_id(colis_id)

        if colis is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Colis not found"
            )

        historique_list = self.repository.get_by_colis(colis_id)

        return [
            HistoriqueLivraisonResponse.model_validate(h)
            for h in historique_list
        ]

    def get_historique(
        self,
        historique_id: int
    ) -> HistoriqueLivraisonResponse:

        historique = self.repository.get_by_id(historique_id)

        if historique is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Delivery history record not found"
            )

        return HistoriqueLivraisonResponse.model_validate(historique)
