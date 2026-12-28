import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.agents.graph import run_agent
from app.core.database import get_db
from app.schemas.chat import (
    AgentActionLogOut,
    AgentApprovalRequest,
    ChatRequest,
    ChatResponse,
)
from app.services import agent_log_service

router = APIRouter(prefix="/agent", tags=["AI Agent & Logs"])


@router.post("/chat", response_model=ChatResponse)
def chat_with_agent(payload: ChatRequest):
    result = run_agent(payload.message)
    return ChatResponse(
        session_id=payload.session_id,
        reply=result["reply"],
        tool_calls=result["tool_calls"],
    )


@router.get("/logs", response_model=list[AgentActionLogOut])
def get_agent_logs(db: Session = Depends(get_db)):
    return agent_log_service.list_logs(db)


@router.post("/logs/{log_id}/approve", response_model=AgentActionLogOut)
def approve_agent_log(
    log_id: uuid.UUID,
    payload: AgentApprovalRequest,
    db: Session = Depends(get_db),
):
    entry = agent_log_service.update_log_status(db, log_id, "approved", payload.approved_by)
    if not entry:
        raise HTTPException(status_code=404, detail="Agent log not found")
    return entry
