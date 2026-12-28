import uuid
from typing import Any

from sqlalchemy.orm import Session

from app.models.agent_logs import AgentActionLog


def list_logs(db: Session, limit: int = 100) -> list[AgentActionLog]:
    return (
        db.query(AgentActionLog)
        .order_by(AgentActionLog.created_at.desc())
        .limit(limit)
        .all()
    )


def log_action(
    db: Session,
    session_id: str,
    tool_name: str,
    draft_payload: dict[str, Any],
    status: str = "executed",
    user_id: uuid.UUID | None = None,
) -> AgentActionLog:
    entry = AgentActionLog(
        session_id=session_id,
        user_id=user_id,
        tool_name=tool_name,
        draft_payload=draft_payload,
        status=status,
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry


def update_log_status(
    db: Session,
    log_id: uuid.UUID,
    status: str,
    approved_by: uuid.UUID | None = None,
) -> AgentActionLog | None:
    entry = db.get(AgentActionLog, log_id)
    if not entry:
        return None
    entry.status = status
    if approved_by:
        entry.approved_by = approved_by
    db.commit()
    db.refresh(entry)
    return entry
