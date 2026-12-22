from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.modules.auth.models import User, UserRole
from app.modules.auth.schemas import UserCreate, UserResponse, UserLogin, LoginUserResponse, UserLogin, TokenResponse
from app.modules.auth.repository import UserRepository
from app.modules.auth.services import AuthService
from app.core.security import hash_password,verify_password,create_access_token
from fastapi import HTTPException, status




class AuthServiceImpl(AuthService):

    def __init__(self, db: Session):
        self.repository = UserRepository(db)

    def register(self, data: UserCreate) -> UserResponse:

        # 1. Restrict public registration roles
        if data.role not in {UserRole.CLIENT, UserRole.LIVREUR}:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="This role cannot register publicly"
            )

        # 2. Check email uniqueness
        if self.repository.get_by_email(str(data.email)):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered"
            )


        # 3. Validate profile association
        if data.role == UserRole.CLIENT:
            if not data.client_expediteur_id or data.livreur_id is not None:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="A client account requires a client profile only"
                )

        if data.role == UserRole.LIVREUR:
            if not data.livreur_id or data.client_expediteur_id is not None:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="A delivery account requires a driver profile only"
                )

        # 4. Hash password
        hashed_password = hash_password(data.password)

        # 5. Create User
        user = User(
            email=str(data.email),
            hashed_password=hashed_password,
            role=data.role,
            client_expediteur_id=data.client_expediteur_id,
            livreur_id=data.livreur_id
        )

        # 6. Persist
        created_user = self.repository.create(user)

        # 7. Return safe response
        return UserResponse.model_validate(created_user)


    def login(self, data: UserLogin) -> TokenResponse:

        user = self.repository.get_by_email(
            data.email.lower().strip()
        )

        if user is None or not verify_password(
            data.password,
            user.hashed_password
        ):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )

        access_token = create_access_token(
            user_id=user.id,
            role=user.role.value
        )

        return TokenResponse(
            access_token=access_token
        )
