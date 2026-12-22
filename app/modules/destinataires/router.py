
from fastapi import APIRouter, Depends, Query, Response, status

from app.modules.destinataires.schemas import (
    DestinataireCreate,
    DestinataireUpdate,
    DestinataireResponse
)
from app.modules.destinataires.service_impl import DestinataireServiceImpl
from app.modules.destinataires.dependencies import get_destinataire_service
from app.modules.auth.dependencies import get_current_user
from app.core.Enums import UserRole
from app.modules.auth.dependencies import require_roles


router = APIRouter(
    prefix="/destinataires",
    tags=["Destinataires"],
    dependencies=[Depends(get_current_user)]
)


@router.post(
    "/",
    response_model=DestinataireResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[
        Depends(require_roles(
            UserRole.CLIENT
        ))
    ]
)
def create_destinataire(
    data: DestinataireCreate,
    service: DestinataireServiceImpl = Depends(get_destinataire_service)
):
    return service.create_destinataire(data)


@router.get(
    "/",
    response_model=list[DestinataireResponse],
    status_code=status.HTTP_200_OK
)
def get_destinataires(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    service: DestinataireServiceImpl = Depends(get_destinataire_service)
):
    return service.get_destinataires(skip, limit)


@router.get(
    "/{destinataire_id}",
    response_model=DestinataireResponse,
    status_code=status.HTTP_200_OK
)
def get_destinataire(
    destinataire_id: int,
    service: DestinataireServiceImpl = Depends(get_destinataire_service)
):
    return service.get_destinataire(destinataire_id)


@router.put(
    "/{destinataire_id}",
    response_model=DestinataireResponse,
    status_code=status.HTTP_200_OK
)
def update_destinataire(
    destinataire_id: int,
    data: DestinataireUpdate,
    service: DestinataireServiceImpl = Depends(get_destinataire_service)
):
    return service.update_destinataire(destinataire_id, data)


@router.delete(
    "/{destinataire_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_destinataire(
    destinataire_id: int,
    service: DestinataireServiceImpl = Depends(get_destinataire_service)
):
    service.delete_destinataire(destinataire_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
