import json
import uuid

from langchain_core.tools import tool

from app.core.database import SessionLocal
from app.schemas.sales import ExchangeReturnCreate
from app.services import return_service


@tool
def create_return_tool(
    order_id: str,
    order_item_id: str,
    type: str,
    reason_code: str,
    replacement_variant_id: str | None = None,
) -> str:
    """Create a return or exchange request (`type` is 'return' or 'exchange')."""
    with SessionLocal() as db:
        rec = return_service.create_return(
            db,
            ExchangeReturnCreate(
                order_id=uuid.UUID(order_id),
                order_item_id=uuid.UUID(order_item_id),
                replacement_variant_id=uuid.UUID(replacement_variant_id) if replacement_variant_id else None,
                type=type,
                reason_code=reason_code,
            ),
        )
        return json.dumps({"id": str(rec.id), "status": rec.status, "type": rec.type})


@tool
def approve_return_tool(return_id: str) -> str:
    """Approve a pending return/exchange and update inventory."""
    with SessionLocal() as db:
        rec = return_service.approve_return(db, uuid.UUID(return_id))
        return json.dumps({"id": str(rec.id), "status": rec.status, "qc_result": rec.qc_result})
