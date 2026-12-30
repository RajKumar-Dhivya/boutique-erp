import json
import uuid
from decimal import Decimal

from langchain_core.tools import tool

from app.core.database import SessionLocal
from app.schemas.products import ProductCreate
from app.services import product_service, stock_service


@tool
def list_products_tool() -> str:
    """List all products and their variants with current stock_qty."""
    with SessionLocal() as db:
        products = product_service.list_products(db)
        data = [
            {
                "id": str(p.id),
                "sku_code": p.sku_code,
                "title": p.title,
                "category": p.category,
                "base_price": float(p.base_price),
                "variants": [
                    {
                        "id": str(v.id),
                        "size": v.size,
                        "color": v.color,
                        "stock_qty": v.stock_qty,
                        "reorder_level": v.reorder_level,
                    }
                    for v in p.variants
                ],
            }
            for p in products
        ]
        return json.dumps(data)


@tool
def low_stock_alerts_tool() -> str:
    """List product variants where stock_qty is at or below reorder_level."""
    with SessionLocal() as db:
        variants = stock_service.list_low_stock(db)
        data = [
            {
                "variant_id": str(v.id),
                "product_id": str(v.product_id),
                "size": v.size,
                "color": v.color,
                "stock_qty": v.stock_qty,
                "reorder_level": v.reorder_level,
            }
            for v in variants
        ]
        return json.dumps(data)


@tool
def create_product_tool(
    sku_code: str,
    title: str,
    category: str,
    base_price: float,
    gst_rate: float = 5.0,
) -> str:
    """Create a new product in the catalog."""
    with SessionLocal() as db:
        product = product_service.create_product(
            db,
            ProductCreate(
                sku_code=sku_code,
                title=title,
                category=category,
                base_price=Decimal(str(base_price)),
                gst_rate=Decimal(str(gst_rate)),
            ),
        )
        return json.dumps({"id": str(product.id), "sku_code": product.sku_code, "title": product.title})


@tool
def update_variant_stock_tool(variant_id: str, new_stock_qty: int) -> str:
    """Set a product variant's stock_qty to a specific value and record the change in stock_ledger."""
    with SessionLocal() as db:
        from app.models.products import ProductVariant

        variant = db.get(ProductVariant, uuid.UUID(variant_id))
        if not variant:
            return json.dumps({"error": f"Variant {variant_id} not found"})

        delta = new_stock_qty - variant.stock_qty
        if delta == 0:
            return json.dumps({"variant_id": variant_id, "stock_qty": variant.stock_qty, "changed": False})

        updated = stock_service.adjust_stock(
            db=db,
            variant_id=variant.id,
            qty_delta=delta,
            txn_type="agent_stock_update",
            ref_table="product_variants",
            ref_id=variant.id,
        )
        db.commit()
        db.refresh(updated)
        return json.dumps({"variant_id": str(updated.id), "stock_qty": updated.stock_qty, "changed": True})
