from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.products import Product, ProductVariant
from app.models.sales import Customer, Order

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/summary")
def get_dashboard_summary(db: Session = Depends(get_db)):
    total_products = db.query(func.count(Product.id)).scalar() or 0
    total_customers = db.query(func.count(Customer.id)).scalar() or 0
    total_orders = db.query(func.count(Order.id)).scalar() or 0
    total_revenue = (
        db.query(func.coalesce(func.sum(Order.grand_total), 0))
        .filter(Order.status != "cancelled")
        .scalar()
    )
    low_stock_count = (
        db.query(func.count(ProductVariant.id))
        .filter(ProductVariant.stock_qty <= ProductVariant.reorder_level)
        .scalar()
        or 0
    )

    return {
        "total_products": total_products,
        "total_customers": total_customers,
        "total_orders": total_orders,
        "total_revenue": float(total_revenue or 0),
        "low_stock_count": low_stock_count,
    }
