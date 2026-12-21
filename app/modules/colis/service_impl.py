
from fastapi import HTTPException, status

from app.modules.colis.service import ColisService
from app.modules.colis.repository import ColisRepository
from app.modules.colis.mapper import ColisMapper
from app.modules.colis.schemas import (
    ColisCreate,
    ColisUpdate,
    ColisResponse
)
from app.core.Enums import Statut
from app.modules.Historique.models import HistoriqueLivraison

from app.modules.expediteurs.repository import ClientExpediteurRepository
from app.modules.destinataires.repository import DestinataireRepository
from app.modules.zones.repository import ZoneRepository
from app.modules.livreurs.repository import LivreurRepository

VALID_TRANSITIONS = {
    Statut.CREE: Statut.COLLECTE,
    Statut.COLLECTE: Statut.ENSTOCK,
    Statut.ENSTOCK: Statut.ENTRANSIT,
    Statut.ENTRANSIT: Statut.LIVRE,
}

class ColisServiceImpl(ColisService):

    def __init__(self, db):
        self.repository = ColisRepository(db)

        self.client_repository = ClientExpediteurRepository(db)
        self.destinataire_repository = DestinataireRepository(db)
        self.zone_repository = ZoneRepository(db)
        self.livreur_repository = LivreurRepository(db)
        

    def _check_relationships(
        self,
        client_id: int,
        destinataire_id: int,
        zone_id: int,
        livreur_id: int | None
    ):

        if self.client_repository.get_by_id(client_id) is None:
            raise HTTPException(
                status_code=404,
                detail="Client expediteur not found"
            )

        if self.destinataire_repository.get_by_id(destinataire_id) is None:
            raise HTTPException(
                status_code=404,
                detail="Destinataire not found"
            )

        if self.zone_repository.get_by_id(zone_id) is None:
            raise HTTPException(
                status_code=404,
                detail="Zone not found"
            )

        if (
            livreur_id is not None
            and self.livreur_repository.get_by_id(livreur_id) is None
        ):
            raise HTTPException(
                status_code=404,
                detail="Livreur not found"
            )

    def _get_colis_or_404(self, colis_id: int):
        colis = self.repository.get_by_id(colis_id)

        if colis is None:
            raise HTTPException(
                status_code=404,
                detail="Colis not found"
            )

        return colis


    @staticmethod
    def validate_status_transition(
        current_status: Statut,
        new_status: Statut
    ):
        expected_status = VALID_TRANSITIONS.get(current_status)

        if expected_status != new_status:
            raise HTTPException(
                status_code=400,
                detail=(
                    f"Invalid status transition: "
                    f"{current_status.value} -> {new_status.value}. "
                    f"Expected: {expected_status.value if expected_status else 'No further transition'}"
                )
            )

    
    @staticmethod
    def validate_status_transition(
        current_status: Statut,
        new_status: Statut
    ):
        expected_status = VALID_TRANSITIONS.get(current_status)

        if expected_status != new_status:
            raise HTTPException(
                status_code=400,
                detail=(
                    f"Invalid status transition: "
                    f"{current_status.value} -> {new_status.value}. "
                    f"Expected: {expected_status.value if expected_status else 'No further transition'}"
                )
            )

    def _check_proof(self, statut: Statut, chemin: str | None):
        if chemin is not None and statut != Statut.LIVRE:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Delivery proof can only be provided when the package is delivered"
            )

    def create_colis(self, data: ColisCreate) -> ColisResponse:

        if self.repository.get_by_numero_suivi(data.numero_suivi):
            raise HTTPException(
                status_code=409,
                detail="Tracking number already exists"
            )

        self._check_relationships(
            data.client_expediteur_id,
            data.destinataire_id,
            data.zone_id,
            data.livreur_id
        )

        self._check_proof(
            data.status,
            data.chemin_preuve_livraison
        )

        colis = ColisMapper.to_model(data)

        historique = HistoriqueLivraison(
            statut=data.status,
            commentaire="Initial package status"
        )

        created = self.repository.create(colis, historique)

        return ColisResponse.model_validate(created)

    def get_colis_list(
        self, skip: int = 0, limit: int = 100
    ) -> list[ColisResponse]:

        colis_list = self.repository.get_all(skip, limit)

        return [
            ColisResponse.model_validate(colis)
            for colis in colis_list
        ]

    def get_colis(self, colis_id: int) -> ColisResponse:

        colis = self._get_colis_or_404(colis_id)

        return ColisResponse.model_validate(colis)

    def update_colis(
    self,
    colis_id: int,
    data: ColisUpdate
    ) -> ColisResponse:

        colis = self._get_colis_or_404(colis_id)

        # 1. Validate relationships
        self._check_relationships(
            data.client_expediteur_id,
            data.destinataire_id,
            data.zone_id,
            data.livreur_id
        )

        # 2. Validate proof of delivery
        self._check_proof(
            data.statut,
            data.chemin_preuve_livraison
        )

        # 3. Validate status transition
        old_status = colis.Status

        if old_status != data.statut:
            self.validate_status_transition(
                old_status,
                data.statut
            )

        # 4. Update Colis attributes
        colis.Description = data.description
        colis.poids = data.poids
        colis.Status = data.statut
        colis.Priorite = data.priorite
        colis.Villedestination = data.ville_destination
        colis.Cheminpreuvelivraison = data.chemin_preuve_livraison
        colis.expediteur_id = data.client_expediteur_id
        colis.destinataire_id = data.destinataire_id
        colis.zone_id = data.zone_id
        colis.livreur_id = data.livreur_id

        # 5. Create history if status changed
        historique = None

        if old_status != data.statut:
            historique = HistoriqueLivraison(
                statut=data.statut,
                commentaire="Package status changed",
                colis=colis
            )

        # 6. Persist changes
        updated = self.repository.update(colis, historique)

        return ColisResponse.model_validate(updated)
    

    def delete_colis(self, colis_id: int) -> None:

        colis = self._get_colis_or_404(colis_id)

        if self.repository.has_history(colis_id):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Cannot delete a package with delivery history"
            )

        self.repository.delete(colis)
