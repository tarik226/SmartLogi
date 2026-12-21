
from sqlalchemy.orm import Session

from app.modules.Historique.models import HistoriqueLivraison


class HistoriqueLivraisonRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(
        self,
        historique: HistoriqueLivraison
    ) -> HistoriqueLivraison:

        self.db.add(historique)
        self.db.commit()
        self.db.refresh(historique)

        return historique

    def get_by_colis(
        self,
        colis_id: int
    ) -> list[HistoriqueLivraison]:

        return (
            self.db.query(HistoriqueLivraison)
            .filter(HistoriqueLivraison.colis_id == colis_id)
            .order_by(HistoriqueLivraison.date_changement.asc())
            .all()
        )

    def get_by_id(
        self,
        historique_id: int
    ) -> HistoriqueLivraison | None:

        return (
            self.db.query(HistoriqueLivraison)
            .filter(HistoriqueLivraison.id == historique_id)
            .first()
        )
