from fastapi import FastAPI

from app.modules.zones.router import router as zones_router
from app.modules.livreurs.router import router as livreurs_router
from app.modules.expediteurs.router import router as clients_router
from app.modules.destinataires.router import router as destinataires_router
from app.modules.colis.router import router as colis_router
from app.modules.Historique.router import router as historique_router
from app.modules.auth.router import router as auth_router
from app.modules.ai.router import router as ai_router





app = FastAPI(title="SmartLogi API")

app.include_router(zones_router,prefix="/api")

app.include_router(livreurs_router, prefix="/api")

app.include_router(clients_router, prefix="/api")

app.include_router(destinataires_router, prefix="/api")

app.include_router(colis_router, prefix="/api")

app.include_router(historique_router, prefix="/api")

app.include_router(auth_router)

app.include_router(ai_router)