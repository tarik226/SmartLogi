
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from pydantic import BaseModel, Field, field_validator

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.core.Enums import Statut, Priorite


class ColisCreate(BaseModel):
    numero_suivi: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=3)
    poids: Decimal = Field(gt=0, max_digits=10, decimal_places=2)

    status: Statut = Statut.CREE
    priorite: Priorite = Priorite.NORMALE

    ville_destination: str = Field(min_length=2, max_length=100)
    chemin_preuve_livraison: str | None = None

    client_expediteur_id: int = Field(gt=0)
    destinataire_id: int = Field(gt=0)
    zone_id: int = Field(gt=0)
    livreur_id: int | None = Field(default=None, gt=0)


ALLOWED_EXTENSIONS = {".jpeg", ".jpg", ".png", ".pdf"}


class ColisUpdate(BaseModel):

    description: str = Field(min_length=3)
    poids: Decimal = Field(gt=0, max_digits=10, decimal_places=2)

    statut: Statut
    priorite: Priorite

    ville_destination: str = Field(min_length=2, max_length=100)
    chemin_preuve_livraison: str | None = None

    client_expediteur_id: int = Field(gt=0)
    destinataire_id: int = Field(gt=0)
    zone_id: int = Field(gt=0)
    livreur_id: int | None = Field(default=None, gt=0)

    @field_validator("chemin_preuve_livraison")
    @classmethod
    def validate_proof_extension(cls, value):

        if value is None or value == "":
            return value

        extension = Path(value).suffix.lower()

        if extension not in ALLOWED_EXTENSIONS:
            raise ValueError(
                "Invalid proof extension. Allowed extensions: JPEG, PNG and PDF."
            )

        return value


class ColisResponse(BaseModel):
    id: int
    NumeroSuivi: str
    Description: str
    poids: Decimal
    Status: Statut
    Priorite: Priorite
    Villedestination: str
    Datecreation: datetime
    Cheminpreuvelivraison: str | None

    expediteur_id: int
    destinataire_id: int
    zone_id: int
    livreur_id: int | None

    model_config = ConfigDict(from_attributes=True)
