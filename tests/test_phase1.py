import pytest
from pathlib import Path
from config.settings import settings
from backend.safety.crisis_workflow import load_crisis_resources, get_static_crisis_message
from backend.database.session import SessionLocal, engine, Base
from backend.database.models import User, ChatSession, ChatMessage, MoodEntry, MemoryRecord, EmergencyContact

def test_settings_load():
    """Verify settings load defaults cleanly."""
    assert settings.PORT == 8000
    assert settings.DATABASE_URL.startswith("sqlite")
    assert "http://127.0.0.1:8501" in settings.cors_origins

def test_crisis_resources_structure():
    """Verify Indian crisis resources config has required fields and last_verified date."""
    resources = load_crisis_resources()
    assert "last_verified" in resources
    assert "mental_health_helplines" in resources
    assert "emergency_services" in resources

    helpline_names = [h["name"] for h in resources["mental_health_helplines"]]
    assert any("Tele-MANAS" in name for name in helpline_names)

    numbers = [h["number"] for h in resources["mental_health_helplines"]]
    assert "14416" in numbers or any("14416" in str(h.get("alternate_number")) for h in resources["mental_health_helplines"])

def test_static_crisis_message_fallback():
    """Verify fail-safe static message contains 112 and Tele-MANAS."""
    msg = get_static_crisis_message()
    assert "112" in msg
    assert "Tele-MANAS" in msg

import uuid

def test_database_models_creation():
    """Test creating tables and basic user entity."""
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        unique_username = f"test_user_{uuid.uuid4().hex[:8]}"
        user = User(username=unique_username, has_consented_memory=True)
        db.add(user)
        db.commit()
        db.refresh(user)

        assert user.id is not None
        assert user.username == unique_username
        assert user.has_consented_memory is True

        # Test adding an emergency contact
        contact = EmergencyContact(
            user_id=user.id,
            name="Emergency Contact 1",
            relationship_label="Sibling",
            phone_number="9876543210"
        )
        db.add(contact)
        db.commit()
        db.refresh(contact)

        assert contact.id is not None
        assert len(user.emergency_contacts) == 1
    finally:
        db.close()
