
from abc import ABC, abstractmethod

from app.modules.Historique.schemas import (
    HistoriqueLivraisonCreate,
    HistoriqueLivraisonResponse
)


class HistoriqueLivraisonService(ABC):

    @abstractmethod
    def create_historique(
        self,
        colis_id: int,
        data: HistoriqueLivraisonCreate
    ) -> HistoriqueLivraisonResponse:
        pass

    @abstractmethod
    def get_historique_by_colis(
        self,
        colis_id: int
    ) -> list[HistoriqueLivraisonResponse]:
        pass

    @abstractmethod
    def get_historique(
        self,
        historique_id: int
    ) -> HistoriqueLivraisonResponse:
        pass
