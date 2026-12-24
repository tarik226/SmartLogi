from sqlalchemy import Integer, String, ForeignKey, Numeric, DECIMAL, DateTime,Enum as SQLAlchemyEnum, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime

from app.core.database import Base
from app.core.Enums import Statut,Priorite
class Colis(Base):
    __tablename__ = 'colis'

    id : Mapped[int] = mapped_column(Integer,primary_key=True,index=True) 

    NumeroSuivi : Mapped[String] = mapped_column(String,unique=True)

    Description : Mapped[String] = mapped_column(String(150),nullable=True)

    poids: Mapped[DECIMAL] = mapped_column(Numeric(10, 2),nullable=False)

    Status = mapped_column(SQLAlchemyEnum(Statut, name="statut_enum"), nullable=False)

    Priorite = mapped_column(SQLAlchemyEnum(Priorite, name="priorite_enum"),nullable=False)   

    Villedestination : Mapped[String] = mapped_column(String)

    Datecreation = mapped_column(DateTime(timezone=True),nullable=False,server_default=func.now())

    Cheminpreuvelivraison : Mapped[String] = mapped_column(String,nullable=True)

    #  clientexpediteur / destinataire / Livreur / historique

    zone_id: Mapped[int] = mapped_column(ForeignKey("zones.id"))

    historique : Mapped[list["HistoriqueLivraison"]] = relationship(back_populates='colis')

    zone: Mapped["Zone"] = relationship(back_populates="colis")

    expediteur : Mapped["ClientExpediteur"] = relationship(back_populates='colis')
    expediteur_id: Mapped[int] = mapped_column(ForeignKey("clientsExpediteurs.id"),nullable=False)

    destinataire : Mapped["Destinataire"] = relationship(back_populates='colis')
    destinataire_id: Mapped[int] = mapped_column(ForeignKey("destinataires.id"),nullable=True)

    livreur : Mapped["Livreur | None"] = relationship(back_populates='colis')
    livreur_id : Mapped[int | None] = mapped_column(ForeignKey("livreurs.id"),nullable=True)

    historique_livraison: Mapped[list["Historique"]] = relationship(
        "HistoriqueLivraison",
        back_populates="colis",
        cascade="all, delete-orphan",
        overlaps="historique"
    )




    