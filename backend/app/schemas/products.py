import uuid
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class ProductVariantCreate(BaseModel):
    size: str
    color: str
    barcode: str | None = None
    stock_qty: int = 0
    reorder_level: int = 5


class ProductVariantOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    product_id: uuid.UUID
    size: str
    color: str
    barcode: str | None
    stock_qty: int
    reorder_level: int
    created_at: datetime


class ProductCreate(BaseModel):
    sku_code: str
    title: str
    category: str
    hsn_code: str | None = None
    gst_rate: Decimal = Decimal("5.00")
    base_price: Decimal


class ProductOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    sku_code: str
    title: str
    category: str
    hsn_code: str | None
    gst_rate: Decimal
    base_price: Decimal
    created_at: datetime
    variants: list[ProductVariantOut] = []


class StockAdjustRequest(BaseModel):
    variant_id: uuid.UUID
    qty_delta: int
    txn_type: str = "manual_adjustment"
    ref_table: str = "manual"
    ref_id: uuid.UUID | None = None


class StockLedgerOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    variant_id: uuid.UUID
    txn_type: str
    qty_delta: int
    ref_table: str
    ref_id: uuid.UUID | None
    created_at: datetime
