import json

from langchain_core.tools import tool

from app.core.database import SessionLocal
from app.schemas.sales import CustomerCreate
from app.services import order_service


@tool
def list_customers_tool() -> str:
    """List customers with their phone, email, and loyalty_points."""
    with SessionLocal() as db:
        customers = order_service.list_customers(db)
        return json.dumps(
            [
                {
                    "id": str(c.id),
                    "name": c.name,
                    "phone": c.phone,
                    "email": c.email,
                    "loyalty_points": c.loyalty_points,
                }
                for c in customers
            ]
        )


@tool
def create_customer_tool(name: str, phone: str | None = None, email: str | None = None) -> str:
    """Create a new customer."""
    with SessionLocal() as db:
        c = order_service.create_customer(db, CustomerCreate(name=name, phone=phone, email=email))
        return json.dumps({"id": str(c.id), "name": c.name})
