
from sqlalchemy.orm import Session

from app.modules.expediteurs.models import ClientExpediteur


class ClientExpediteurRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, client: ClientExpediteur) -> ClientExpediteur:
        self.db.add(client)
        self.db.commit()
        self.db.refresh(client)
        return client

    def get_all(
        self,
        skip: int = 0,
        limit: int = 100
    ) -> list[ClientExpediteur]:
        return (
            self.db.query(ClientExpediteur)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_by_id(self, client_id: int) -> ClientExpediteur | None:
        return (
            self.db.query(ClientExpediteur)
            .filter(ClientExpediteur.id == client_id)
            .first()
        )

    def get_by_email(self, email: str) -> ClientExpediteur | None:
        return (
            self.db.query(ClientExpediteur)
            .filter(ClientExpediteur.email == email)
            .first()
        )

    def update(self, client: ClientExpediteur) -> ClientExpediteur:
        self.db.commit()
        self.db.refresh(client)
        return client

    def delete(self, client: ClientExpediteur) -> None:
        self.db.delete(client)
        self.db.commit()
