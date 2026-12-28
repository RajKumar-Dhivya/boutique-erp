import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class UserRoleCreate(BaseModel):
    email: str
    full_name: str
    role: str
    is_active: bool = True


class UserRoleUpdate(BaseModel):
    full_name: str | None = None
    role: str | None = None
    is_active: bool | None = None


class UserRoleOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    email: str
    full_name: str
    role: str
    is_active: bool
    created_at: datetime
