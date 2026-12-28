import uuid

from sqlalchemy.orm import Session

from app.models.users import UserRole
from app.schemas.users import UserRoleCreate, UserRoleUpdate


def list_users(db: Session) -> list[UserRole]:
    return db.query(UserRole).order_by(UserRole.created_at.desc()).all()


def create_user(db: Session, data: UserRoleCreate) -> UserRole:
    user = UserRole(**data.model_dump())
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def update_user(db: Session, user_id: uuid.UUID, data: UserRoleUpdate) -> UserRole | None:
    user = db.get(UserRole, user_id)
    if not user:
        return None
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(user, field, value)
    db.commit()
    db.refresh(user)
    return user
