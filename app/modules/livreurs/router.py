
from fastapi import APIRouter,Depends,Query,Response,status

from app.modules.livreurs.schemas import LivreurCreate,LivreurUpdate,LivreurResponse
from app.modules.livreurs.service_impl import LivreurServiceImpl
from app.modules.livreurs.dependencies import get_livreur_service
from app.modules.auth.dependencies import get_current_user


router = APIRouter(prefix="/livreurs",tags=["Livreurs"],dependencies=[Depends(get_current_user)])


# CREATE
@router.post("/",response_model=LivreurResponse,status_code=status.HTTP_201_CREATED)

def create_livreur(
    data: LivreurCreate,
    service: LivreurServiceImpl = Depends(get_livreur_service)
):
    return service.create_livreur(data)


# READ ALL
@router.get("/",response_model=list[LivreurResponse],status_code=status.HTTP_200_OK)

def get_livreurs(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    service: LivreurServiceImpl = Depends(get_livreur_service)
):
    return service.get_livreurs(skip, limit)


# READ ONE
@router.get("/{livreur_id}",response_model=LivreurResponse,status_code=status.HTTP_200_OK)

def get_livreur(
    livreur_id: int,
    service: LivreurServiceImpl = Depends(get_livreur_service)
):
    return service.get_livreur(livreur_id)


# UPDATE
@router.put("/{livreur_id}",response_model=LivreurResponse,status_code=status.HTTP_200_OK)

def update_livreur(
    livreur_id: int,
    data: LivreurUpdate,
    service: LivreurServiceImpl = Depends(get_livreur_service)
):
    return service.update_livreur(livreur_id, data)


# DELETE
@router.delete("/{livreur_id}",status_code=status.HTTP_204_NO_CONTENT)

def delete_livreur(
    livreur_id: int,
    service: LivreurServiceImpl = Depends(get_livreur_service)
):
    service.delete_livreur(livreur_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
