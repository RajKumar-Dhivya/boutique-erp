from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.procurement import (
    GoodsReceiptCreate,
    GoodsReceiptOut,
    PurchaseOrderCreate,
    PurchaseOrderOut,
    SupplierCreate,
    SupplierOut,
)
from app.services import procurement_service

router = APIRouter(prefix="/procurement", tags=["Procurement"])


@router.get("/suppliers", response_model=list[SupplierOut])
def get_suppliers(db: Session = Depends(get_db)):
    return procurement_service.list_suppliers(db)


@router.post("/suppliers", response_model=SupplierOut, status_code=201)
def create_supplier(payload: SupplierCreate, db: Session = Depends(get_db)):
    return procurement_service.create_supplier(db, payload)


@router.get("/purchase-orders", response_model=list[PurchaseOrderOut])
def get_purchase_orders(db: Session = Depends(get_db)):
    return procurement_service.list_purchase_orders(db)


@router.post("/purchase-orders", response_model=PurchaseOrderOut, status_code=201)
def create_purchase_order(payload: PurchaseOrderCreate, db: Session = Depends(get_db)):
    return procurement_service.create_purchase_order(db, payload)


@router.get("/goods-receipts", response_model=list[GoodsReceiptOut])
def get_goods_receipts(db: Session = Depends(get_db)):
    return procurement_service.list_goods_receipts(db)


@router.post("/goods-receipts", response_model=GoodsReceiptOut, status_code=201)
def create_goods_receipt(payload: GoodsReceiptCreate, db: Session = Depends(get_db)):
    return procurement_service.record_goods_receipt(db, payload)
