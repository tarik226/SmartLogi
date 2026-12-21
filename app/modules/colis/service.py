
from abc import ABC, abstractmethod

from app.modules.colis.schemas import (
    ColisCreate,
    ColisUpdate,
    ColisResponse
)



class ColisService(ABC):

    @abstractmethod
    def create_colis(self, data: ColisCreate) -> ColisResponse:
        pass

    @abstractmethod
    def get_colis_list(
        self, skip: int = 0, limit: int = 100
    ) -> list[ColisResponse]:
        pass

    @abstractmethod
    def get_colis(self, colis_id: int) -> ColisResponse:
        pass

    @abstractmethod
    def update_colis(
        self, colis_id: int, data: ColisUpdate
    ) -> ColisResponse:
        pass

    @abstractmethod
    def delete_colis(self, colis_id: int) -> None:
        pass
