
from sqlalchemy.orm import Session

from app.modules.livreurs.models import Livreur


class LivreurRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, livreur: Livreur) -> Livreur:
        self.db.add(livreur)
        self.db.commit()
        self.db.refresh(livreur)
        return livreur

    def get_all(
        self,
        skip: int = 0,
        limit: int = 100
    ) -> list[Livreur]:
        return (
            self.db.query(Livreur)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_by_id(self, livreur_id: int) -> Livreur | None:
        return (
            self.db.query(Livreur)
            .filter(Livreur.id == livreur_id)
            .first()
        )

    def update(self, livreur: Livreur) -> Livreur:
        self.db.commit()
        self.db.refresh(livreur)
        return livreur

    def delete(self, livreur: Livreur) -> None:
        self.db.delete(livreur)
        self.db.commit()
