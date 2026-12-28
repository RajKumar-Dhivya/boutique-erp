import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.products import (
    ProductCreate,
    ProductOut,
    ProductVariantCreate,
    ProductVariantOut,
    StockAdjustRequest,
    StockLedgerOut,
)
from app.services import product_service, stock_service

router = APIRouter(prefix="/products", tags=["Products & Inventory"])


@router.get("", response_model=list[ProductOut])
def get_products(db: Session = Depends(get_db)):
    return product_service.list_products(db)


@router.post("", response_model=ProductOut, status_code=201)
def create_product(payload: ProductCreate, db: Session = Depends(get_db)):
    return product_service.create_product(db, payload)


@router.post("/{product_id}/variants", response_model=ProductVariantOut, status_code=201)
def add_variant(
    product_id: uuid.UUID,
    payload: ProductVariantCreate,
    db: Session = Depends(get_db),
):
    try:
        return product_service.add_variant(db, product_id, payload)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get("/low-stock", response_model=list[ProductVariantOut])
def get_low_stock(db: Session = Depends(get_db)):
    return stock_service.list_low_stock(db)


@router.get("/ledger", response_model=list[StockLedgerOut])
def get_stock_ledger(db: Session = Depends(get_db)):
    return stock_service.list_ledger(db)


@router.post("/stock-adjust", response_model=ProductVariantOut)
def adjust_stock(payload: StockAdjustRequest, db: Session = Depends(get_db)):
    try:
        variant = stock_service.adjust_stock(
            db=db,
            variant_id=payload.variant_id,
            qty_delta=payload.qty_delta,
            txn_type=payload.txn_type,
            ref_table=payload.ref_table,
            ref_id=payload.ref_id,
        )
        db.commit()
        db.refresh(variant)
        return variant
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
