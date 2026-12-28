import uuid

from sqlalchemy.orm import Session, selectinload

from app.models.products import Product, ProductVariant
from app.schemas.products import ProductCreate, ProductVariantCreate


def list_products(db: Session) -> list[Product]:
    return (
        db.query(Product)
        .options(selectinload(Product.variants))
        .order_by(Product.created_at.desc())
        .all()
    )


def create_product(db: Session, data: ProductCreate) -> Product:
    product = Product(**data.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


def add_variant(
    db: Session, product_id: uuid.UUID, data: ProductVariantCreate
) -> ProductVariant:
    product = db.get(Product, product_id)
    if not product:
        raise ValueError(f"Product {product_id} not found")
    variant = ProductVariant(product_id=product_id, **data.model_dump())
    db.add(variant)
    db.commit()
    db.refresh(variant)
    return variant
