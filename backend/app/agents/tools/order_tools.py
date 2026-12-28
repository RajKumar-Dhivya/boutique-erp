import json
import uuid

from langchain_core.tools import tool

from app.core.database import SessionLocal
from app.schemas.sales import OrderCreate, OrderItemCreate
from app.services import agent_log_service, order_service


@tool
def list_orders_tool(limit: int = 10) -> str:
    """List recent orders with their order_no, status, channel, and grand_total."""
    with SessionLocal() as db:
        orders = order_service.list_orders(db)[:limit]
        data = [
            {
                "id": str(o.id),
                "order_no": o.order_no,
                "status": o.status,
                "channel": o.channel,
                "grand_total": float(o.grand_total),
                "created_at": o.created_at.isoformat(),
            }
            for o in orders
        ]
        return json.dumps(data)


@tool
def create_order_tool(
    items: list[dict],
    customer_id: str | None = None,
    channel: str = "store",
) -> str:
    """Create a new order. `items` must be a list of {"variant_id": "<uuid>", "qty": <int>}."""
    with SessionLocal() as db:
        order_in = OrderCreate(
            customer_id=uuid.UUID(customer_id) if customer_id else None,
            channel=channel,
            items=[OrderItemCreate(variant_id=uuid.UUID(i["variant_id"]), qty=i["qty"]) for i in items],
        )
        order = order_service.create_order(db, order_in)
        agent_log_service.log_action(
            db,
            session_id="agent",
            tool_name="create_order_tool",
            draft_payload={"order_id": str(order.id), "order_no": order.order_no},
        )
        return json.dumps(
            {
                "id": str(order.id),
                "order_no": order.order_no,
                "status": order.status,
                "grand_total": float(order.grand_total),
            }
        )


@tool
def cancel_order_tool(order_id: str) -> str:
    """Cancel an existing order by its UUID and restore stock."""
    with SessionLocal() as db:
        order = order_service.cancel_order(db, uuid.UUID(order_id))
        agent_log_service.log_action(
            db,
            session_id="agent",
            tool_name="cancel_order_tool",
            draft_payload={"order_id": str(order.id), "order_no": order.order_no},
        )
        return json.dumps({"id": str(order.id), "order_no": order.order_no, "status": order.status})
