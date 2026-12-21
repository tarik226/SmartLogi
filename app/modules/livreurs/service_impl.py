
from fastapi import HTTPException, status

from app.modules.livreurs.service import LivreurService
from app.modules.livreurs.repository import LivreurRepository
from app.modules.livreurs.mapper import LivreurMapper
from app.modules.livreurs.schemas import (
    LivreurCreate,
    LivreurUpdate,
    LivreurResponse
)
from app.modules.zones.repository import ZoneRepository


class LivreurServiceImpl(LivreurService):

    def __init__(self, db):
        self.repository = LivreurRepository(db)
        self.zone_repository = ZoneRepository(db)

    def _get_livreur_or_404(self, livreur_id: int):
        livreur = self.repository.get_by_id(livreur_id)

        if livreur is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Livreur not found"
            )

        return livreur

    def _check_zone_exists(self, zone_id: int):
        zone = self.zone_repository.get_by_id(zone_id)

        if zone is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Zone not found"
            )

    def create_livreur(
        self,
        data: LivreurCreate
    ) -> LivreurResponse:

        self._check_zone_exists(data.zone_id)

        livreur = LivreurMapper.to_model(data)

        created_livreur = self.repository.create(livreur)

        return LivreurResponse.model_validate(created_livreur)

    def get_livreurs(
        self,
        skip: int = 0,
        limit: int = 100
    ) -> list[LivreurResponse]:

        livreurs = self.repository.get_all(skip, limit)

        return [
            LivreurResponse.model_validate(livreur)
            for livreur in livreurs
        ]

    def get_livreur(
        self,
        livreur_id: int
    ) -> LivreurResponse:

        livreur = self._get_livreur_or_404(livreur_id)

        return LivreurResponse.model_validate(livreur)

    def update_livreur(
        self,
        livreur_id: int,
        data: LivreurUpdate
    ) -> LivreurResponse:

        livreur = self._get_livreur_or_404(livreur_id)

        self._check_zone_exists(data.zone_id)

        livreur.nom = data.nom
        livreur.prenom = data.prenom
        livreur.telephone = data.telephone
        livreur.vehicule = data.vehicule
        livreur.zone_id = data.zone_id

        updated_livreur = self.repository.update(livreur)

        return LivreurResponse.model_validate(updated_livreur)

    def delete_livreur(self, livreur_id: int) -> None:

        livreur = self._get_livreur_or_404(livreur_id)

        self.repository.delete(livreur)
