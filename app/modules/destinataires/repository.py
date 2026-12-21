
from sqlalchemy.orm import Session

from app.modules.destinataires.models import Destinataire


class DestinataireRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, destinataire: Destinataire) -> Destinataire:
        self.db.add(destinataire)
        self.db.commit()
        self.db.refresh(destinataire)
        return destinataire

    def get_all(
        self,
        skip: int = 0,
        limit: int = 100
    ) -> list[Destinataire]:
        return (
            self.db.query(Destinataire)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_by_id(self, destinataire_id: int) -> Destinataire | None:
        return (
            self.db.query(Destinataire)
            .filter(Destinataire.id == destinataire_id)
            .first()
        )

    def update(self, destinataire: Destinataire) -> Destinataire:
        self.db.commit()
        self.db.refresh(destinataire)
        return destinataire

    def delete(self, destinataire: Destinataire) -> None:
        self.db.delete(destinataire)
        self.db.commit()
