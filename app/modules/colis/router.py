
from fastapi import APIRouter, Depends, Query, Response, status

from app.modules.colis.schemas import (
    ColisCreate,
    ColisUpdate,
    ColisResponse
)
from app.core.Enums import UserRole
from app.modules.auth.dependencies import require_roles
from app.modules.colis.dependencies import get_colis_service
from app.modules.colis.service_impl import ColisServiceImpl
from app.modules.auth.dependencies import get_current_user


router = APIRouter(
    prefix="/colis",
    tags=["Colis"],
    dependencies=[Depends(get_current_user)]
)


@router.post("/",response_model=ColisResponse,status_code=status.HTTP_201_CREATED,dependencies=[
        Depends(require_roles(
            UserRole.CLIENT
        ))
    ])
def create_colis(data: ColisCreate,service: ColisServiceImpl = Depends(get_colis_service)):
    return service.create_colis(data)


@router.get("/",response_model=list[ColisResponse],status_code=status.HTTP_200_OK,dependencies=[
        Depends(require_roles(
            UserRole.CLIENT
        ))
    ])
def get_colis_list(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    service: ColisServiceImpl = Depends(get_colis_service)
):
    return service.get_colis_list(skip, limit)


@router.get("/{colis_id}",response_model=ColisResponse,status_code=status.HTTP_200_OK,dependencies=[
        Depends(require_roles(
            UserRole.CLIENT
        ))
    ])
def get_colis(colis_id: int,service: ColisServiceImpl = Depends(get_colis_service)):
    return service.get_colis(colis_id)


@router.put("/{colis_id}",response_model=ColisResponse,status_code=status.HTTP_200_OK,
    dependencies=[Depends(require_roles(UserRole.LIVREUR))])
def update_colis(
    colis_id: int,
    data: ColisUpdate,
    service: ColisServiceImpl = Depends(get_colis_service),
):
    return service.update_colis(colis_id, data)


@router.delete("/{colis_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_colis(colis_id: int,service: ColisServiceImpl = Depends(get_colis_service)):
    service.delete_colis(colis_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
