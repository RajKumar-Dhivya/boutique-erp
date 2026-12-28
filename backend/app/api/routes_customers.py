from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.sales import CustomerCreate, CustomerOut
from app.services import order_service

router = APIRouter(prefix="/customers", tags=["Customers"])


@router.get("", response_model=list[CustomerOut])
def get_customers(db: Session = Depends(get_db)):
    return order_service.list_customers(db)


@router.post("", response_model=CustomerOut, status_code=201)
def create_customer(payload: CustomerCreate, db: Session = Depends(get_db)):
    return order_service.create_customer(db, payload)
