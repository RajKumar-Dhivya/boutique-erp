import json
import uuid
from decimal import Decimal

from langchain_core.tools import tool

from app.core.database import SessionLocal
from app.schemas.procurement import PurchaseOrderCreate, SupplierCreate
from app.services import procurement_service


@tool
def list_suppliers_tool() -> str:
    """List all suppliers."""
    with SessionLocal() as db:
        suppliers = procurement_service.list_suppliers(db)
        return json.dumps(
            [{"id": str(s.id), "name": s.name, "city": s.city, "phone": s.phone} for s in suppliers]
        )


@tool
def create_supplier_tool(name: str, city: str | None = None, phone: str | None = None) -> str:
    """Create a new supplier."""
    with SessionLocal() as db:
        s = procurement_service.create_supplier(db, SupplierCreate(name=name, city=city, phone=phone))
        return json.dumps({"id": str(s.id), "name": s.name})


@tool
def create_purchase_order_tool(po_number: str, supplier_id: str, total_amount: float = 0.0) -> str:
    """Create a new draft purchase order for a supplier."""
    with SessionLocal() as db:
        po = procurement_service.create_purchase_order(
            db,
            PurchaseOrderCreate(
                po_number=po_number,
                supplier_id=uuid.UUID(supplier_id),
                total_amount=Decimal(str(total_amount)),
            ),
        )
        return json.dumps({"id": str(po.id), "po_number": po.po_number, "status": po.status})
