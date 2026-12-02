import logging
from typing import Dict, Any, List

logger = logging.getLogger("mindcare.agents.wellness")

class WellnessAgent:
    """
    Wellness & Mindfulness Agent.
    Recommends tailored, non-clinical grounding exercises (Box Breathing,
    5-4-3-2-1 Somatic Grounding, Cognitive Thought Reframing) based on emotional context.
    """

    def process(self, emotion: str, user_input: str) -> Dict[str, Any]:
        exercises: List[str] = []
        guidance: str = ""

        if emotion in ["fear", "anxiety"] or "panic" in user_input.lower():
            exercises = ["4-4-4-4 Box Breathing", "5-4-3-2-1 Somatic Grounding"]
            guidance = "I recommend anchoring your autonomic nervous system with a quick 4-4-4-4 Box Breathing cycle."
        elif emotion in ["anger", "frustration"]:
            exercises = ["Progressive Muscle Relaxation", "Thought Reframing"]
            guidance = "Let's take a pause before responding. A gentle physical release and thought reframing can help."
        elif emotion in ["sadness", "loneliness"]:
            exercises = ["Self-Compassion Letter", "Gentle Hydration & Rest"]
            guidance = "Give yourself unconditional kindness right now. No expectations to perform."
        else:
            exercises = ["Mindful Gratitude Pause", "Box Breathing"]
            guidance = "A moment of mindful presence can sustain your calm."

        return {
            "agent": "wellness_agent",
            "recommended_exercises": exercises,
            "guidance": guidance
        }

wellness_agent = WellnessAgent()
