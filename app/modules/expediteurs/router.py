
from fastapi import APIRouter, Depends, Query, Response, status

from app.modules.expediteurs.schemas import (
    ClientExpediteurCreate,
    ClientExpediteurUpdate,
    ClientExpediteurResponse
)
from app.modules.expediteurs.service_impl import ClientExpediteurServiceImpl
from app.modules.expediteurs.dependencies import get_client_service
from app.modules.auth.dependencies import get_current_user


router = APIRouter(
    prefix="/clients",
    tags=["Clients Expediteurs"],
    dependencies=[Depends(get_current_user)]
)


@router.post(
    "/",
    response_model=ClientExpediteurResponse,
    status_code=status.HTTP_201_CREATED
)
def create_client(
    data: ClientExpediteurCreate,
    service: ClientExpediteurServiceImpl = Depends(get_client_service)
):
    return service.create_client(data)


@router.get(
    "/",
    response_model=list[ClientExpediteurResponse],
    status_code=status.HTTP_200_OK
)
def get_clients(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    service: ClientExpediteurServiceImpl = Depends(get_client_service)
):
    return service.get_clients(skip, limit)


@router.get(
    "/{client_id}",
    response_model=ClientExpediteurResponse,
    status_code=status.HTTP_200_OK
)
def get_client(
    client_id: int,
    service: ClientExpediteurServiceImpl = Depends(get_client_service)
):
    return service.get_client(client_id)


@router.put(
    "/{client_id}",
    response_model=ClientExpediteurResponse,
    status_code=status.HTTP_200_OK
)
def update_client(
    client_id: int,
    data: ClientExpediteurUpdate,
    service: ClientExpediteurServiceImpl = Depends(get_client_service)
):
    return service.update_client(client_id, data)


@router.delete(
    "/{client_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_client(
    client_id: int,
    service: ClientExpediteurServiceImpl = Depends(get_client_service)
):
    service.delete_client(client_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
