import logging
from typing import Dict, Any
from backend.safety.crisis_workflow import load_crisis_resources, get_static_crisis_message
from backend.services.human_support import human_support_service

logger = logging.getLogger("mindcare.agents.crisis")

class CrisisSafetyAgent:
    """
    Crisis Safety Agent & Workflow.
    Triggered whenever the Deterministic Safety Screen fires.
    Provides immediate compassionate de-escalation, grounds the user,
    and returns verified Indian emergency resources (Tele-MANAS, 112).
    Fail-safe: Even if external LLM fails, guaranteed safe static text is returned.
    """

    def process(self, user_message: str, session_id: str, severity: str, triggered_rules: list) -> Dict[str, Any]:
        logger.warning(f"CRISIS SAFETY AGENT TRIGGERED for session '{session_id}' (Severity: {severity})")

        # 1. Log event securely via Human Support Service (anonymized)
        human_support_service.log_escalation_event(
            session_id=session_id,
            severity=severity,
            triggered_rules=triggered_rules
        )

        # 2. Get verified crisis resources for India
        crisis_resources = load_crisis_resources()

        # 3. Guaranteed safe static de-escalation response
        static_reply = (
            "### 🚨 Your safety and life are our absolute priority\n\n"
            "I hear how much unbearable weight, exhaustion, and pain you are feeling right now. "
            "Please know that **you do not have to carry this alone**, and there is free, confidential, "
            "and compassionate human support ready for you right this second.\n\n"
            "**Immediate Helplines (India - Free & 24/7):**\n"
            "- 📞 **Tele-MANAS**: Call **14416** or **1800-891-4416** *(Govt. of India mental health support in 20+ regional languages)*\n"
            "- 🚨 **National Emergency**: Call **112**\n"
            "- 📞 **KIRAN Helpline**: Call **1800-599-0019**\n"
            "- 💬 **Vandrevala Foundation**: WhatsApp or Call **+91 9999 666 555**\n\n"
            "Please reach out to one of these services or a loved one right now."
        )

        return {
            "agent": "crisis_safety_agent",
            "reply": static_reply,
            "is_crisis": True,
            "severity": severity,
            "crisis_resources": crisis_resources,
            "suggested_exercises": ["4-4-4-4 Box Breathing"]
        }

crisis_safety_agent = CrisisSafetyAgent()
