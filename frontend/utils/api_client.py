import os
import json
from pathlib import Path
from typing import Dict, Any, List, Optional
import requests

BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")


def _get(path: str, timeout: float = 4.0) -> Optional[Any]:
    try:
        res = requests.get(f"{BACKEND_URL}{path}", timeout=timeout)
        if res.status_code == 200:
            return res.json()
    except Exception:
        pass
    return None


def _post(path: str, payload: Dict[str, Any], timeout: float = 8.0) -> Optional[Dict[str, Any]]:
    try:
        res = requests.post(f"{BACKEND_URL}{path}", json=payload, timeout=timeout)
        if res.status_code in (200, 201):
            return res.json()
        return {"_error": res.json().get("detail", f"HTTP {res.status_code}")}
    except Exception as e:
        return {"_error": str(e)}


def _put(path: str, payload: Dict[str, Any], timeout: float = 5.0) -> Optional[Dict[str, Any]]:
    try:
        res = requests.put(f"{BACKEND_URL}{path}", json=payload, timeout=timeout)
        if res.status_code == 200:
            return res.json()
        return {"_error": res.json().get("detail", f"HTTP {res.status_code}")}
    except Exception as e:
        return {"_error": str(e)}


def _delete(path: str, timeout: float = 5.0) -> Optional[Dict[str, Any]]:
    try:
        res = requests.delete(f"{BACKEND_URL}{path}", timeout=timeout)
        if res.status_code == 200:
            return res.json()
        return {"_error": res.json().get("detail", f"HTTP {res.status_code}")}
    except Exception as e:
        return {"_error": str(e)}


def get_crisis_resources() -> Dict[str, Any]:
    data = _get("/api/v1/crisis-resources")
    if data:
        return data
    local_path = Path("config/crisis_resources.json")
    if local_path.exists():
        with open(local_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def send_chat_message(session_uuid: str, message: str, username: str) -> Dict[str, Any]:
    res = _post("/api/v1/chat/message", {
        "session_uuid": session_uuid,
        "message": message,
        "username": username,
    })
    if res and "_error" not in res:
        return res
    # Safe static fallback if backend unreachable
    return {
        "session_uuid": session_uuid,
        "reply": (
            "The backend service is temporarily unreachable. If you are in crisis, please call "
            "**Tele-MANAS (14416)** or **112** immediately. Otherwise, please verify the FastAPI backend is running."
        ),
        "is_crisis": False,
        "detected_emotion": "unknown",
        "suggested_exercises": ["4-4-4-4 Box Breathing"],
        "_offline": True,
    }


def predict_emotion(text: str) -> Optional[Dict[str, Any]]:
    res = _post("/api/v1/ml/predict-emotion", {"text": text})
    if res and "_error" not in res:
        return res
    return None


def log_mood(username: str, mood: str, intensity: int, note: str) -> Optional[Dict[str, Any]]:
    return _post("/api/v1/mood/", {
        "username": username,
        "mood": mood,
        "intensity": intensity,
        "note": note or None,
    })


def get_mood_history(username: str) -> List[Dict[str, Any]]:
    return _get(f"/api/v1/mood/{username}") or []


def get_mood_analytics(username: str) -> Dict[str, Any]:
    return _get(f"/api/v1/mood/{username}/analytics") or {
        "username": username,
        "total_entries": 0,
        "average_intensity": 0.0,
        "mood_counts": {},
        "recent_trend": [],
    }


def get_memory_consent(username: str) -> bool:
    data = _get(f"/api/v1/memory/{username}/consent")
    return bool(data and data.get("has_consented"))


def set_memory_consent(username: str, has_consented: bool) -> Optional[Dict[str, Any]]:
    return _post("/api/v1/memory/consent", {"username": username, "has_consented": has_consented})


def list_memories(username: str) -> List[Dict[str, Any]]:
    return _get(f"/api/v1/memory/{username}") or []


def create_memory(username: str, memory_text: str, category: str) -> Optional[Dict[str, Any]]:
    return _post("/api/v1/memory/", {"username": username, "memory_text": memory_text, "category": category})


def update_memory(memory_id: int, memory_text: str, category: str) -> Optional[Dict[str, Any]]:
    return _put(f"/api/v1/memory/{memory_id}", {"memory_text": memory_text, "category": category})


def delete_memory(memory_id: int) -> Optional[Dict[str, Any]]:
    return _delete(f"/api/v1/memory/{memory_id}")


def purge_memories(username: str) -> Optional[Dict[str, Any]]:
    return _delete(f"/api/v1/memory/purge/{username}")


def export_memories(username: str) -> Optional[Dict[str, Any]]:
    return _get(f"/api/v1/memory/{username}/export")


def list_contacts(username: str) -> List[Dict[str, Any]]:
    return _get(f"/api/v1/contacts/{username}") or []


def add_contact(username: str, name: str, relationship_label: str, phone_number: str, is_notified_on_sos: bool) -> Optional[Dict[str, Any]]:
    return _post("/api/v1/contacts/", {
        "username": username,
        "name": name,
        "relationship_label": relationship_label,
        "phone_number": phone_number,
        "is_notified_on_sos": is_notified_on_sos,
    })


def delete_contact(contact_id: int) -> Optional[Dict[str, Any]]:
    return _delete(f"/api/v1/contacts/{contact_id}")


def trigger_sos_check(username: str) -> Optional[Dict[str, Any]]:
    return _post(f"/api/v1/contacts/sos/{username}", {})


def get_system_status() -> Optional[Dict[str, Any]]:
    return _get("/api/v1/system/status")


def update_llm_provider(provider: str, model: Optional[str] = None) -> Optional[Dict[str, Any]]:
    payload: Dict[str, Any] = {"llm_provider": provider}
    if model:
        payload["llm_model"] = model
    return _post("/api/v1/system/provider", payload)


def get_ml_info() -> Optional[Dict[str, Any]]:
    return _get("/api/v1/system/ml-info")
