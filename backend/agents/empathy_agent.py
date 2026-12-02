import logging
from typing import Dict, Any, List
from backend.ai.llm_provider import llm

logger = logging.getLogger("mindcare.agents.empathy")

class EmpathyAgent:
    """
    Empathy Agent.
    Engages in compassionate, non-judgmental reflective dialogue inspired by
    Cognitive Behavioral Therapy (CBT) and Dialectical Behavior Therapy (DBT).
    Non-negotiable rule: Never claims sentience or human physical affection.
    """

    SYSTEM_PROMPT = (
        "You are the Empathy Agent of MindCare AI, a gentle mental wellness companion. "
        "Use reflective listening, validate the user's emotional experience, and encourage self-compassion. "
        "Never diagnose illnesses, never claim to be human, and do not encourage emotional dependence."
    )

    def process(self, user_message: str, detected_emotion: str = "calm", user_memories: List[str] = None) -> Dict[str, Any]:
        context = f"Detected emotional tone: {detected_emotion}.\n"
        if user_memories:
            context += f"Relevant user coping preferences: {'; '.join(user_memories)}.\n"

        prompt = f"{context}User says: {user_message}"
        response_text = llm.generate(self.SYSTEM_PROMPT, prompt)

        return {
            "agent": "empathy_agent",
            "reply": response_text,
            "tone": "compassionate_reflective"
        }

empathy_agent = EmpathyAgent()
