import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.sales import ExchangeReturnCreate, ExchangeReturnOut
from app.services import return_service

router = APIRouter(prefix="/returns", tags=["Exchanges & Returns"])


@router.get("", response_model=list[ExchangeReturnOut])
def get_returns(db: Session = Depends(get_db)):
    return return_service.list_returns(db)


@router.post("", response_model=ExchangeReturnOut, status_code=201)
def create_return(payload: ExchangeReturnCreate, db: Session = Depends(get_db)):
    try:
        return return_service.create_return(db, payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/{return_id}/approve", response_model=ExchangeReturnOut)
def approve_return(
    return_id: uuid.UUID,
    approved_by: uuid.UUID | None = None,
    db: Session = Depends(get_db),
):
    try:
        return return_service.approve_return(db, return_id, approved_by)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
