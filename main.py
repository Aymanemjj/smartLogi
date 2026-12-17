from fastapi import FastAPI
from pydantic import BaseModel

from modules.clients.router import router as client_router
from modules.packages.router import router as package_router
from modules.recepients.router import router as recepient_router
from modules.couriers.router import router as courier_router
from modules.zones.router import router as zone_routes
from modules.delivery_history.router import router as delivery_history_router

app = FastAPI()

app.include_router(client_router, prefix='/clients', tags=["Clients"])
app.include_router(package_router, prefix="/colis", tags=["Colis"])
app.include_router(recepient_router, prefix="destinataires", tags=["Destinataires"])
app.include_router(courier_router, prefix="/livreurs", tags=["Livreur"])
app.include_router(zone_routes, prefix="/zones", tags=["Zones"])
app.include_router(delivery_history_router, prefix="/delivery-history", tags=["Delivery history"])