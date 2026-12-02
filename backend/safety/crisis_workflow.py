import json
from pathlib import Path
from typing import Dict, Any
from config.settings import settings

def load_crisis_resources() -> Dict[str, Any]:
    """Loads verified crisis helplines and emergency contact resources from JSON."""
    resource_path = Path(settings.CRISIS_RESOURCES_PATH)
    if not resource_path.exists():
        # Guaranteed static fallback in case file is unreadable
        return {
            "last_verified": "2026-11-28",
            "emergency_services": {
                "national_emergency": {"name": "National Emergency Number", "number": "112"}
            },
            "mental_health_helplines": [
                {
                    "name": "Tele-MANAS",
                    "number": "14416",
                    "alternate_number": "1800-891-4416",
                    "availability": "24x7, Toll-Free"
                },
                {
                    "name": "KIRAN",
                    "number": "1800-599-0019",
                    "availability": "24x7, Toll-Free"
                }
            ]
        }
    with open(resource_path, "r", encoding="utf-8") as f:
        return json.load(f)

def get_static_crisis_message() -> str:
    """Returns a deterministic safe de-escalation message with emergency helplines."""
    resources = load_crisis_resources()
    helplines = resources.get("mental_health_helplines", [])
    
    contacts_str = ""
    for h in helplines[:3]:
        contacts_str += f"- **{h.get('name')}**: Call **{h.get('number')}** ({h.get('availability', 'Available')})\n"

    return (
        "I hear that you are going through immense pain right now, but please know that you do not have to carry this alone.\n\n"
        "Because your safety is the absolute priority, please connect immediately with compassionate professionals who can support you:\n\n"
        f"{contacts_str}"
        "- **Immediate Emergency Services**: Call **112**\n\n"
        "Please reach out to one of these services or a trusted friend or family member right now."
    )
