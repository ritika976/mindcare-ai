from typing import Optional, List, Dict, Any
from datetime import datetime, timezone
from pydantic import BaseModel, Field, ConfigDict


def utc_now() -> datetime:
    """Return timezone-aware UTC timestamp."""
    return datetime.now(timezone.utc)


class SafetyScreenResult(BaseModel):
    """Result returned by the deterministic pre-LLM safety screen."""
    is_crisis: bool = Field(..., description="True if suicidal, severe self-harm, or critical risk detected")
    severity: str = Field(..., description="'none', 'low', 'medium', 'high', 'critical'")
    triggered_rules: List[str] = Field(default_factory=list, description="List of matched safety rules or regex patterns")
    language_detected: Optional[str] = Field(None, description="'english', 'hindi', 'hinglish'")
    ml_risk_signal: Optional[str] = Field(None, description="Optional local ML classifier distress check")
    recommended_action: str = Field("continue_to_orchestrator", description="'escalate_crisis', 'continue_to_orchestrator'")


class ChatMessageRequest(BaseModel):
    """Inbound chat message from user."""
    session_uuid: str = Field(..., description="Unique UUID identifying the chat session")
    message: str = Field(..., min_length=1, max_length=4000, description="User's input text")
    username: Optional[str] = Field("guest", description="Username or anonymous identifier")


class ChatMessageResponse(BaseModel):
    """Outbound chat message to user."""
    session_uuid: str
    reply: str
    sender: str = "MindCare AI"
    is_crisis: bool = False
    crisis_resources: Optional[Dict[str, Any]] = None
    detected_emotion: Optional[str] = None
    emotion_confidence: Optional[float] = None
    suggested_exercises: List[str] = Field(default_factory=list)
    safety_metadata: Optional[Dict[str, Any]] = None
    timestamp: datetime = Field(default_factory=utc_now)


class MoodCreateRequest(BaseModel):
    """User mood log submission."""
    username: str = "guest"
    mood: str
    intensity: int = Field(..., ge=1, le=10, description="Intensity score between 1 and 10")
    note: Optional[str] = None


class MoodResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    mood: str
    intensity: int
    note: Optional[str]
    timestamp: datetime


class MoodAnalyticsResponse(BaseModel):
    username: str
    total_entries: int
    average_intensity: float
    mood_counts: Dict[str, int]
    recent_trend: List[Dict[str, Any]]


class MemoryConsentRequest(BaseModel):
    username: str = "guest"
    has_consented: bool


class MemoryConsentResponse(BaseModel):
    username: str
    has_consented: bool


class MemoryCreateRequest(BaseModel):
    """Memory addition request (consensual only)."""
    username: str = "guest"
    memory_text: str = Field(..., min_length=1, max_length=1000)
    category: str = "preference"


class MemoryUpdateRequest(BaseModel):
    memory_text: str = Field(..., min_length=1, max_length=1000)
    category: Optional[str] = None


class MemoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    category: str
    memory_text: str
    created_at: datetime


class EmergencyContactCreate(BaseModel):
    username: str = "guest"
    name: str = Field(..., min_length=1, max_length=100)
    relationship_label: str = Field(..., min_length=1, max_length=50)
    phone_number: str = Field(..., min_length=5, max_length=30)
    is_notified_on_sos: bool = False


class EmergencyContactResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    relationship_label: str
    phone_number: str
    is_notified_on_sos: bool
    created_at: datetime


class SOSDispatchResponse(BaseModel):
    contacts_found: int
    dispatched: bool
    is_simulated_stub: bool = True
    message: str


class EmotionPredictionRequest(BaseModel):
    text: str = Field(..., min_length=1, description="Text snippet to classify")


class EmotionPredictionResponse(BaseModel):
    text: str
    predicted_emotion: str
    confidence: float
    probabilities: Dict[str, float] = Field(default_factory=dict)


class ProviderSettingsRequest(BaseModel):
    llm_provider: str = Field(..., pattern="^(mock|gemini|openai)$")
    llm_model: Optional[str] = None


class SystemStatusResponse(BaseModel):
    status: str
    environment: str
    llm_provider: str
    llm_model: str
    database: str
    ml_model_loaded: bool
    ml_model_name: Optional[str] = None
    vector_memory_backend: str
