
from abc import ABC, abstractmethod

from app.modules.destinataires.schemas import (
    DestinataireCreate,
    DestinataireUpdate,
    DestinataireResponse
)


class DestinataireService(ABC):

    @abstractmethod
    def create_destinataire(
        self, data: DestinataireCreate
    ) -> DestinataireResponse:
        pass

    @abstractmethod
    def get_destinataires(
        self, skip: int = 0, limit: int = 100
    ) -> list[DestinataireResponse]:
        pass

    @abstractmethod
    def get_destinataire(
        self, destinataire_id: int
    ) -> DestinataireResponse:
        pass

    @abstractmethod
    def update_destinataire(
        self, destinataire_id: int, data: DestinataireUpdate
    ) -> DestinataireResponse:
        pass

    @abstractmethod
    def delete_destinataire(self, destinataire_id: int) -> None:
        pass
