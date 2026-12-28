import uuid

from sqlalchemy.orm import Session

from app.models.procurement import GoodsReceipt, PurchaseOrder, Supplier
from app.schemas.procurement import (
    GoodsReceiptCreate,
    PurchaseOrderCreate,
    SupplierCreate,
)
from app.services.stock_service import adjust_stock


def list_suppliers(db: Session) -> list[Supplier]:
    return db.query(Supplier).order_by(Supplier.created_at.desc()).all()


def create_supplier(db: Session, data: SupplierCreate) -> Supplier:
    supplier = Supplier(**data.model_dump())
    db.add(supplier)
    db.commit()
    db.refresh(supplier)
    return supplier


def list_purchase_orders(db: Session) -> list[PurchaseOrder]:
    return db.query(PurchaseOrder).order_by(PurchaseOrder.created_at.desc()).all()


def create_purchase_order(db: Session, data: PurchaseOrderCreate) -> PurchaseOrder:
    po = PurchaseOrder(**data.model_dump())
    db.add(po)
    db.commit()
    db.refresh(po)
    return po


def list_goods_receipts(db: Session) -> list[GoodsReceipt]:
    return db.query(GoodsReceipt).order_by(GoodsReceipt.received_at.desc()).all()


def record_goods_receipt(db: Session, data: GoodsReceiptCreate) -> GoodsReceipt:
    receipt = GoodsReceipt(**data.model_dump())
    db.add(receipt)
    db.flush()

    good_qty = max(0, data.received_qty - data.damaged_qty)
    if good_qty > 0:
        adjust_stock(
            db=db,
            variant_id=data.variant_id,
            qty_delta=good_qty,
            txn_type="goods_receipt",
            ref_table="goods_receipts",
            ref_id=receipt.id,
        )

    po = db.get(PurchaseOrder, data.po_id)
    if po and po.status == "draft":
        po.status = "received"

    db.commit()
    db.refresh(receipt)
    return receipt
