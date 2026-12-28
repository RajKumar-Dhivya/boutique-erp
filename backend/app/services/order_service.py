import uuid
from decimal import Decimal

from sqlalchemy.orm import Session, selectinload

from app.models.products import Product, ProductVariant
from app.models.sales import Customer, Order, OrderItem
from app.schemas.sales import CustomerCreate, OrderCreate
from app.services.stock_service import adjust_stock


def list_customers(db: Session) -> list[Customer]:
    return db.query(Customer).order_by(Customer.created_at.desc()).all()


def create_customer(db: Session, data: CustomerCreate) -> Customer:
    customer = Customer(**data.model_dump())
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer


def list_orders(db: Session) -> list[Order]:
    return (
        db.query(Order)
        .options(selectinload(Order.items))
        .order_by(Order.created_at.desc())
        .all()
    )


def create_order(db: Session, data: OrderCreate) -> Order:
    if not data.items:
        raise ValueError("Order must contain at least one item")

    order_no = f"ORD-{uuid.uuid4().hex[:8].upper()}"
    order = Order(
        order_no=order_no,
        customer_id=data.customer_id,
        channel=data.channel,
        status="confirmed",
        created_by=data.created_by,
    )
    db.add(order)
    db.flush()

    subtotal = Decimal("0")
    tax_total = Decimal("0")

    for item_in in data.items:
        variant = db.get(ProductVariant, item_in.variant_id)
        if not variant:
            raise ValueError(f"Variant {item_in.variant_id} not found")
        product = db.get(Product, variant.product_id)
        if not product:
            raise ValueError(f"Product {variant.product_id} not found")

        unit_price = Decimal(product.base_price)
        line_total = unit_price * item_in.qty
        line_tax = line_total * (Decimal(product.gst_rate) / Decimal("100"))

        subtotal += line_total
        tax_total += line_tax

        order_item = OrderItem(
            order_id=order.id,
            variant_id=variant.id,
            qty=item_in.qty,
            unit_price=unit_price,
            line_total=line_total,
        )
        db.add(order_item)

        adjust_stock(
            db=db,
            variant_id=variant.id,
            qty_delta=-item_in.qty,
            txn_type="sale",
            ref_table="orders",
            ref_id=order.id,
        )

    order.subtotal = subtotal
    order.tax_total = tax_total
    order.grand_total = subtotal + tax_total

    if data.customer_id:
        customer = db.get(Customer, data.customer_id)
        if customer:
            customer.loyalty_points += int(order.grand_total // 100)

    db.commit()
    db.refresh(order)
    return order


def cancel_order(db: Session, order_id: uuid.UUID) -> Order:
    order = db.query(Order).options(selectinload(Order.items)).filter(Order.id == order_id).first()
    if not order:
        raise ValueError(f"Order {order_id} not found")
    if order.status == "cancelled":
        raise ValueError(f"Order {order.order_no} is already cancelled")

    for item in order.items:
        adjust_stock(
            db=db,
            variant_id=item.variant_id,
            qty_delta=item.qty,
            txn_type="order_cancel",
            ref_table="orders",
            ref_id=order.id,
        )

    order.status = "cancelled"
    db.commit()
    db.refresh(order)
    return order
