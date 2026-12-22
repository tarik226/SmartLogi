
from fastapi import (
    APIRouter,
    Depends,
    Query,
    Response,
    status,
)

from app.modules.zones.schemas import (
    ZoneCreate,
    ZoneUpdate,
    ZoneResponse,
)
from app.core.Enums import UserRole
from app.modules.auth.dependencies import require_roles

from app.modules.zones.service import ZoneService
from app.modules.zones.service_impl import ZoneServiceImpl
from app.modules.zones.dependencies import get_zone_service
from app.modules.auth.dependencies import get_current_user


router = APIRouter(
    prefix="/zones",
    tags=["Zones"],
    dependencies=[Depends(get_current_user)]
)


# CREATE
@router.post(
    "/",
    response_model=ZoneResponse,
    status_code=status.HTTP_201_CREATED
)
def create_zone(
    data: ZoneCreate,
    service: ZoneService = Depends(get_zone_service)
):
    return service.create_zone(data)


# READ ALL
@router.get(
    "/",
    response_model=list[ZoneResponse],
    status_code=status.HTTP_200_OK,
    dependencies=[
        Depends(require_roles(
            UserRole.CLIENT
        ))
    ]
)
def get_zones(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    service: ZoneServiceImpl = Depends(get_zone_service)
):
    return service.get_zones(skip, limit)


# READ ONE
@router.get(
    "/{zone_id}",
    response_model=ZoneResponse,
    status_code=status.HTTP_200_OK
)
def get_zone(
    zone_id: int,
    service: ZoneServiceImpl = Depends(get_zone_service)
):
    return service.get_zone(zone_id)


# UPDATE
@router.put(
    "/{zone_id}",
    response_model=ZoneResponse,
    status_code=status.HTTP_200_OK
)
def update_zone(
    zone_id: int,
    data: ZoneUpdate,
    service: ZoneServiceImpl = Depends(get_zone_service)
):
    return service.update_zone(zone_id, data)


# DELETE
@router.delete(
    "/{zone_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_zone(
    zone_id: int,
    service: ZoneServiceImpl = Depends(get_zone_service)
):
    service.delete_zone(zone_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
