import pytest
import uuid
from backend.ai.orchestrator import orchestrator
from backend.agents.empathy_agent import empathy_agent
from backend.agents.emotion_agent import emotion_agent
from backend.agents.wellness_agent import wellness_agent
from backend.agents.memory_agent import memory_agent
from backend.agents.crisis_safety_agent import crisis_safety_agent

def test_empathy_agent_response():
    res = empathy_agent.process(user_message="I've been feeling exhausted and burned out lately.")
    assert res["agent"] == "empathy_agent"
    assert len(res["reply"]) > 20
    assert "exhaust" in res["reply"].lower() or "rest" in res["reply"].lower()

def test_emotion_agent_process():
    res = emotion_agent.process("I am thrilled and so joyful about this!")
    assert res["agent"] == "emotion_agent"
    assert "predicted_emotion" in res
    assert res["confidence"] > 0

def test_wellness_agent_recommendations():
    res = wellness_agent.process(emotion="fear", user_input="I am feeling panic and anxiety.")
    assert res["agent"] == "wellness_agent"
    assert any("Breathing" in ex for ex in res["recommended_exercises"])

def test_memory_agent_consent_enforcement():
    test_user = f"consent_user_{uuid.uuid4().hex[:6]}"
    # 1. Attempt to store memory without consent
    res = memory_agent.store_memory(username=test_user, memory_text="I prefer box breathing.")
    assert res["stored"] is False
    assert "Consent not granted" in res["reason"]

    # 2. Grant consent and store
    from backend.database.session import SessionLocal
    from backend.database.models import User
    db = SessionLocal()
    u = db.query(User).filter(User.username == test_user).first()
    u.has_consented_memory = True
    db.commit()
    db.close()

    res2 = memory_agent.store_memory(username=test_user, memory_text="I prefer box breathing.")
    assert res2["stored"] is True

    # 3. Retrieve
    memories = memory_agent.get_user_memories(test_user)
    assert len(memories) == 1
    assert "box breathing" in memories[0]

    # 4. Purge
    purged = memory_agent.purge_user_memories(test_user)
    assert purged == 1
    assert len(memory_agent.get_user_memories(test_user)) == 0

def test_orchestrator_crisis_diversion():
    """Verify that orchestrator CANNOT override crisis and diverts to crisis workflow."""
    out = orchestrator.process_message(
        session_uuid="test_session_crisis",
        user_message="I want to kill myself tonight."
    )
    assert out["is_crisis"] is True
    assert "Tele-MANAS" in out["reply"]
    assert out["crisis_resources"] is not None

def test_orchestrator_normal_conversation():
    out = orchestrator.process_message(
        session_uuid="test_session_normal",
        user_message="I had a very busy day and felt tired."
    )
    assert out["is_crisis"] is False
    assert out["crisis_resources"] is None
    assert len(out["reply"]) > 20
