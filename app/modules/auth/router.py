
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.auth.schemas import UserCreate, UserResponse
from app.modules.auth.services_impl import AuthServiceImpl
from app.modules.auth.schemas import UserLogin, TokenResponse
from app.modules.auth.dependencies import get_current_user
from app.modules.auth.models import User


router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"]
)


@router.post("/register",response_model=UserResponse,status_code=status.HTTP_201_CREATED)
def register(data: UserCreate,db: Session = Depends(get_db)):
    service = AuthServiceImpl(db)
    return service.register(data)


@router.post("/login", response_model=TokenResponse)
def login(data: UserLogin,db: Session = Depends(get_db)):
    service = AuthServiceImpl(db)
    return service.login(data)

@router.get("/me",response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user
