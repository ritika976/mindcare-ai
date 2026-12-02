from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database.session import get_db
from backend.database.models import ChatSession, ChatMessage
from backend.schemas import ChatMessageRequest, ChatMessageResponse
from backend.ai.orchestrator import orchestrator

router = APIRouter(prefix="/api/v1/chat", tags=["Chat & Triage"])


@router.post("/message", response_model=ChatMessageResponse)
def handle_chat_message(req: ChatMessageRequest, db: Session = Depends(get_db)):
    """
    Primary chat conversational exchange endpoint.
    Passes message through the deterministic pre-LLM safety screen and LangGraph orchestrator.
    Privacy: Never logs raw message content; stores anonymized placeholder if safety tripped.
    """
    session_rec = db.query(ChatSession).filter(ChatSession.session_uuid == req.session_uuid).first()
    if not session_rec:
        session_rec = ChatSession(session_uuid=req.session_uuid)
        db.add(session_rec)
        db.commit()
        db.refresh(session_rec)

    result = orchestrator.process_message(
        session_uuid=req.session_uuid,
        user_message=req.message,
        username=req.username or "guest",
    )

    # Store metadata/messages without raw content exposure in analytics/logs
    user_msg_rec = ChatMessage(
        session_id=session_rec.id,
        sender="user",
        content="[redacted_for_privacy]" if result["is_crisis"] else "[session_message]",
        safety_tripped=result["is_crisis"],
    )
    db.add(user_msg_rec)

    agent_msg_rec = ChatMessage(
        session_id=session_rec.id,
        sender="crisis_system" if result["is_crisis"] else "agent",
        content=result["reply"],
        detected_emotion=result.get("detected_emotion"),
        safety_tripped=result["is_crisis"],
    )
    db.add(agent_msg_rec)
    db.commit()

    return ChatMessageResponse(
        session_uuid=req.session_uuid,
        reply=result["reply"],
        sender="MindCare AI",
        is_crisis=result["is_crisis"],
        crisis_resources=result.get("crisis_resources"),
        detected_emotion=result.get("detected_emotion"),
        emotion_confidence=result.get("emotion_confidence"),
        suggested_exercises=result.get("suggested_exercises", []),
        safety_metadata=result.get("safety_metadata"),
    )
