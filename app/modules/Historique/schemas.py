
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.core.Enums import Statut


class HistoriqueLivraisonCreate(BaseModel):
    statut: Statut
    commentaire: str | None = Field(
        default=None,
        max_length=500
    )


class HistoriqueLivraisonResponse(BaseModel):
    id: int
    statut: Statut
    date_changement: datetime
    commentaire: str | None
    colis_id: int

    model_config = ConfigDict(from_attributes=True)
