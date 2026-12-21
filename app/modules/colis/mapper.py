
from app.modules.colis.models import Colis
from app.modules.colis.schemas import ColisCreate


class ColisMapper:

    @staticmethod
    def to_model(data: ColisCreate) -> Colis:
        return Colis(
            NumeroSuivi=data.numero_suivi,
            Description=data.description,
            poids=data.poids,
            Status=data.status,
            Priorite=data.priorite,
            Villedestination=data.ville_destination,
            Cheminpreuvelivraison=data.chemin_preuve_livraison,
            expediteur_id=data.client_expediteur_id,
            destinataire_id=data.destinataire_id,
            zone_id=data.zone_id,
            livreur_id=data.livreur_id
        )




#     {
#   "reference": "COLIS-2026-001",
#   "description": "Document administratif",
#   "poids": 1.5,
#   "adresse_collecte": "12 Avenue Hassan II, Casablanca",
#   "adresse_livraison": "25 Rue Zerktouni, Casablanca",
#   "client_expediteur_id": 1,
#   "destinataire_id": 1,
#   "zone_id": 1,
#   "livreur_id": 1
# }
