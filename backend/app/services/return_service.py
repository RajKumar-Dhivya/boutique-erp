import uuid

from sqlalchemy.orm import Session

from app.models.sales import ExchangeReturn, OrderItem
from app.schemas.sales import ExchangeReturnCreate
from app.services.stock_service import adjust_stock


def list_returns(db: Session) -> list[ExchangeReturn]:
    return db.query(ExchangeReturn).order_by(ExchangeReturn.created_at.desc()).all()


def create_return(db: Session, data: ExchangeReturnCreate) -> ExchangeReturn:
    item = db.get(OrderItem, data.order_item_id)
    if not item:
        raise ValueError(f"OrderItem {data.order_item_id} not found")

    record = ExchangeReturn(**data.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def approve_return(
    db: Session, return_id: uuid.UUID, approved_by: uuid.UUID | None = None
) -> ExchangeReturn:
    record = db.get(ExchangeReturn, return_id)
    if not record:
        raise ValueError(f"ExchangeReturn {return_id} not found")
    if record.status == "approved":
        return record

    item = db.get(OrderItem, record.order_item_id)
    if item:
        adjust_stock(
            db=db,
            variant_id=item.variant_id,
            qty_delta=1,
            txn_type="return_in",
            ref_table="exchanges_returns",
            ref_id=record.id,
        )
    if record.type == "exchange" and record.replacement_variant_id:
        adjust_stock(
            db=db,
            variant_id=record.replacement_variant_id,
            qty_delta=-1,
            txn_type="exchange_out",
            ref_table="exchanges_returns",
            ref_id=record.id,
        )

    record.status = "approved"
    record.qc_result = "passed"
    record.approved_by = approved_by
    db.commit()
    db.refresh(record)
    return record
