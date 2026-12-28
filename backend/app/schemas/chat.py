import uuid
from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict


class ChatRequest(BaseModel):
    session_id: str = "default-session"
    message: str
    user_id: uuid.UUID | None = None


class ChatResponse(BaseModel):
    session_id: str
    reply: str
    tool_calls: list[dict[str, Any]] = []


class AgentActionLogOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    session_id: str
    user_id: uuid.UUID | None
    tool_name: str
    draft_payload: dict[str, Any]
    status: str
    approved_by: uuid.UUID | None
    created_at: datetime
    updated_at: datetime


class AgentApprovalRequest(BaseModel):
    approved_by: uuid.UUID | None = None
