import uuid

from sqlalchemy.orm import Session

from app.models.products import ProductVariant, StockLedger


def adjust_stock(
    db: Session,
    variant_id: uuid.UUID,
    qty_delta: int,
    txn_type: str,
    ref_table: str,
    ref_id: uuid.UUID | None = None,
) -> ProductVariant:
    """Atomically update variant stock_qty and record an entry in stock_ledger."""
    variant = db.get(ProductVariant, variant_id)
    if not variant:
        raise ValueError(f"ProductVariant {variant_id} not found")

    new_qty = variant.stock_qty + qty_delta
    if new_qty < 0:
        raise ValueError(
            f"Insufficient stock for variant {variant_id}: available={variant.stock_qty}, delta={qty_delta}"
        )

    variant.stock_qty = new_qty
    ledger = StockLedger(
        variant_id=variant_id,
        txn_type=txn_type,
        qty_delta=qty_delta,
        ref_table=ref_table,
        ref_id=ref_id,
    )
    db.add(ledger)
    return variant


def list_low_stock(db: Session) -> list[ProductVariant]:
    return (
        db.query(ProductVariant)
        .filter(ProductVariant.stock_qty <= ProductVariant.reorder_level)
        .order_by(ProductVariant.stock_qty.asc())
        .all()
    )


def list_ledger(db: Session, limit: int = 100) -> list[StockLedger]:
    return (
        db.query(StockLedger)
        .order_by(StockLedger.created_at.desc())
        .limit(limit)
        .all()
    )
