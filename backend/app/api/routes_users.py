import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.users import UserRoleCreate, UserRoleOut, UserRoleUpdate
from app.services import user_service

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("", response_model=list[UserRoleOut])
def get_users(db: Session = Depends(get_db)):
    return user_service.list_users(db)


@router.post("", response_model=UserRoleOut, status_code=201)
def create_user(payload: UserRoleCreate, db: Session = Depends(get_db)):
    return user_service.create_user(db, payload)


@router.patch("/{user_id}", response_model=UserRoleOut)
def update_user(user_id: uuid.UUID, payload: UserRoleUpdate, db: Session = Depends(get_db)):
    user = user_service.update_user(db, user_id, payload)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
