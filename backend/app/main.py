from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import (
    routes_chat,
    routes_customers,
    routes_dashboard,
    routes_orders,
    routes_procurement,
    routes_products,
    routes_returns,
    routes_users,
)
from app.core.config import settings

app = FastAPI(title=settings.app_name, debug=settings.debug)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    return {"status": "ok", "app": settings.app_name}


app.include_router(routes_dashboard.router, prefix="/api")
app.include_router(routes_products.router, prefix="/api")
app.include_router(routes_orders.router, prefix="/api")
app.include_router(routes_customers.router, prefix="/api")
app.include_router(routes_procurement.router, prefix="/api")
app.include_router(routes_returns.router, prefix="/api")
app.include_router(routes_users.router, prefix="/api")
app.include_router(routes_chat.router, prefix="/api")
