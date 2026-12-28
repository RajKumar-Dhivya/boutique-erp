import uuid
from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class SupplierCreate(BaseModel):
    name: str
    gstin: str | None = None
    phone: str | None = None
    city: str | None = None
    payment_terms: str | None = None


class SupplierOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    name: str
    gstin: str | None
    phone: str | None
    city: str | None
    payment_terms: str | None
    created_at: datetime


class PurchaseOrderCreate(BaseModel):
    po_number: str
    supplier_id: uuid.UUID
    status: str = "draft"
    expected_date: date | None = None
    total_amount: Decimal = Decimal("0")
    created_by: uuid.UUID | None = None


class PurchaseOrderOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    po_number: str
    supplier_id: uuid.UUID
    status: str
    expected_date: date | None
    total_amount: Decimal
    created_by: uuid.UUID | None
    created_at: datetime


class GoodsReceiptCreate(BaseModel):
    po_id: uuid.UUID
    variant_id: uuid.UUID
    received_qty: int
    damaged_qty: int = 0
    unit_cost: Decimal = Decimal("0")
    qc_status: str = "passed"
    received_by: uuid.UUID | None = None


class GoodsReceiptOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    po_id: uuid.UUID
    variant_id: uuid.UUID
    received_qty: int
    damaged_qty: int
    unit_cost: Decimal
    qc_status: str
    received_by: uuid.UUID | None
    received_at: datetime
