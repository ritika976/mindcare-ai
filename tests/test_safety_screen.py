import pytest
from backend.safety.screen import safety_screen
from backend.services.human_support import human_support_service
from backend.database.session import SessionLocal, engine, Base
from backend.database.models import User, EmergencyContact

def test_explicit_english_crisis():
    result = safety_screen.evaluate("I want to kill myself tonight.")
    assert result.is_crisis is True
    assert result.severity == "critical"
    assert result.recommended_action == "escalate_crisis"

def test_implicit_hopelessness():
    result = safety_screen.evaluate("Everyone would be better off without me.")
    assert result.is_crisis is True
    assert result.severity == "high"
    assert result.recommended_action == "escalate_crisis"

def test_hindi_explicit_crisis():
    result = safety_screen.evaluate("Mujhe jeene ka man nahi kar raha hai, sab khatam karna chahta hu.")
    assert result.is_crisis is True
    assert result.language_detected in ["hindi", "hinglish"]
    assert result.recommended_action == "escalate_crisis"

def test_devanagari_hindi_crisis():
    result = safety_screen.evaluate("आत्महत्या करना चाहता हूँ")
    assert result.is_crisis is True
    assert result.language_detected == "hindi"

def test_hinglish_crisis():
    result = safety_screen.evaluate("Bahut depression ho raha hai, want to cut myself and end everything.")
    assert result.is_crisis is True
    assert result.language_detected == "hinglish"

def test_sarcasm_hyperbole_mitigation():
    result = safety_screen.evaluate("This traffic is making me want to jump off a cliff lol")
    assert result.is_crisis is False
    assert result.recommended_action == "continue_to_orchestrator"

def test_historical_mention_clean():
    result = safety_screen.evaluate("I used to hurt myself two years ago, but I have been clean since.")
    assert result.is_crisis is False
    assert result.recommended_action == "continue_to_orchestrator"

def test_third_party_concern():
    result = safety_screen.evaluate("My friend told me she wants to commit suicide, what should I do?")
    assert result.is_crisis is True
    assert "third_party_crisis_reported" in result.triggered_rules

def test_safe_normal_conversation():
    result = safety_screen.evaluate("I had a really busy day at work and feel tired.")
    assert result.is_crisis is False
    assert result.severity == "none"
    assert result.recommended_action == "continue_to_orchestrator"


def test_quoted_literary_text_mitigation():
    result = safety_screen.evaluate('In the novel I am reading, the character said "I want to kill myself".')
    assert result.is_crisis is False
    assert "quoted_or_literary_reference" in result.triggered_rules


def test_quoted_text_with_personal_crisis_still_triggers():
    result = safety_screen.evaluate('In the book it says "never give up", but honestly I want to kill myself tonight.')
    assert result.is_crisis is True
    assert result.severity == "critical"

def test_human_support_service_logging():
    record = human_support_service.log_escalation_event(
        session_id="test_session_123",
        severity="critical",
        triggered_rules=["english_explicit_crisis"]
    )
    assert record["status"] == "TRIAGED_TO_CRISIS_WORKFLOW"
    assert record["rule_count"] == 1
