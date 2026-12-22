
from fastapi import APIRouter, Depends, status

from app.modules.Historique.schemas import HistoriqueLivraisonCreate,HistoriqueLivraisonResponse

from app.modules.Historique.dependencies import get_historique_service
from app.modules.Historique.service_impl import HistoriqueLivraisonServiceImpl
from app.modules.auth.dependencies import get_current_user

router = APIRouter(
    tags=["Historique Livraison"],
    dependencies=[Depends(get_current_user)]
)


@router.post(
    "/colis/{colis_id}/historique",
    response_model=HistoriqueLivraisonResponse,
    status_code=status.HTTP_201_CREATED
)
def create_historique(
    colis_id: int,
    data: HistoriqueLivraisonCreate,
    service: HistoriqueLivraisonServiceImpl = Depends(get_historique_service)
):
    return service.create_historique(colis_id, data)


@router.get(
    "/colis/{colis_id}/historique",
    response_model=list[HistoriqueLivraisonResponse],
    status_code=status.HTTP_200_OK
)
def get_historique_by_colis(
    colis_id: int,
    service: HistoriqueLivraisonServiceImpl = Depends(get_historique_service)
):
    return service.get_historique_by_colis(colis_id)


@router.get(
    "/historique/{historique_id}",
    response_model=HistoriqueLivraisonResponse,
    status_code=status.HTTP_200_OK
)
def get_historique(
    historique_id: int,
    service: HistoriqueLivraisonServiceImpl = Depends(get_historique_service)
):
    return service.get_historique(historique_id)
