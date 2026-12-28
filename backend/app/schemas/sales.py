import uuid
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class CustomerCreate(BaseModel):
    name: str
    phone: str | None = None
    email: str | None = None
    address: str | None = None


class CustomerOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    name: str
    phone: str | None
    email: str | None
    address: str | None
    loyalty_points: int
    created_at: datetime


class OrderItemCreate(BaseModel):
    variant_id: uuid.UUID
    qty: int


class OrderItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    order_id: uuid.UUID
    variant_id: uuid.UUID
    qty: int
    unit_price: Decimal
    line_total: Decimal


class OrderCreate(BaseModel):
    customer_id: uuid.UUID | None = None
    channel: str = "store"
    created_by: uuid.UUID | None = None
    items: list[OrderItemCreate]


class OrderOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    order_no: str
    customer_id: uuid.UUID | None
    channel: str
    status: str
    subtotal: Decimal
    tax_total: Decimal
    grand_total: Decimal
    created_by: uuid.UUID | None
    created_at: datetime
    items: list[OrderItemOut] = []


class ExchangeReturnCreate(BaseModel):
    order_id: uuid.UUID
    order_item_id: uuid.UUID
    replacement_variant_id: uuid.UUID | None = None
    type: str
    reason_code: str
    refund_or_diff: Decimal = Decimal("0")
    created_by: uuid.UUID | None = None


class ExchangeReturnOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    order_id: uuid.UUID
    order_item_id: uuid.UUID
    replacement_variant_id: uuid.UUID | None
    type: str
    reason_code: str
    qc_result: str
    refund_or_diff: Decimal
    status: str
    created_by: uuid.UUID | None
    approved_by: uuid.UUID | None
    created_at: datetime
