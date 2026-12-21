
from sqlalchemy.orm import Session

from app.modules.colis.models import Colis
from app.modules.Historique.models import HistoriqueLivraison


class ColisRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(
        self,
        colis: Colis,
        historique: HistoriqueLivraison
    ) -> Colis:
        try:
            self.db.add(colis)
            self.db.flush()

            historique.colis_id = colis.id
            self.db.add(historique)

            self.db.commit()
            self.db.refresh(colis)

            return colis
        except Exception:
            self.db.rollback()
            raise

    def get_all(
        self,
        skip: int = 0,
        limit: int = 100
    ) -> list[Colis]:
        return (
            self.db.query(Colis)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_by_id(self, colis_id: int) -> Colis | None:
        return (
            self.db.query(Colis)
            .filter(Colis.id == colis_id)
            .first()
        )

    def get_by_numero_suivi(self, numero_suivi: str) -> Colis | None:
        return (
            self.db.query(Colis)
            .filter(Colis.NumeroSuivi == numero_suivi)
            .first()
        )

    def update(
        self,
        colis: Colis,
        historique: HistoriqueLivraison | None = None
    ) -> Colis:
        try:
            if historique is not None:
                colis.historique.append(historique)

            self.db.commit()
            self.db.refresh(colis)

            return colis
        except Exception:
            self.db.rollback()
            raise

    def has_history(self, colis_id: int) -> bool:
        return (
            self.db.query(HistoriqueLivraison)
            .filter(HistoriqueLivraison.colis_id == colis_id)
            .first()
        ) is not None

    def delete(self, colis: Colis) -> None:
        self.db.delete(colis)
        self.db.commit()
