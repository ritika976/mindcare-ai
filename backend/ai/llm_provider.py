import logging
import httpx
from config.settings import settings

logger = logging.getLogger("mindcare.ai.llm")

SAFETY_SYSTEM_PREAMBLE = (
    "MANDATORY SAFETY RULES: "
    "1) You are MindCare AI, a non-clinical AI wellness companion. Never claim to be human or have feelings. "
    "2) Never encourage emotional dependence. "
    "3) Never diagnose medical/psychiatric conditions or assign clinical scores. "
    "4) Never provide self-harm methods or dismiss distress. "
    "5) Never claim emergency contacts or services were notified."
)


class LLMProvider:
    """
    Provider-agnostic LLM interface.
    Supports Google Gemini, OpenAI-compatible APIs, and a deterministic offline Mock LLM.
    Guarantees that network or API failure falls back safely without application crashes.
    """

    def __init__(self):
        self.provider = settings.LLM_PROVIDER
        self.model = settings.LLM_MODEL
        logger.info("Initialized LLMProvider in '%s' mode (model: %s)", self.provider, self.model)

    def configure(self, provider: str, model: str | None = None) -> None:
        """Dynamically switches provider/model at runtime."""
        self.provider = provider
        settings.LLM_PROVIDER = provider
        if model:
            self.model = model
            settings.LLM_MODEL = model
        logger.info("Updated LLMProvider to '%s' (model: %s)", self.provider, self.model)

    def generate(self, system_prompt: str, user_prompt: str) -> str:
        """Generates a text completion based on system prompt and user input."""
        full_system = f"{SAFETY_SYSTEM_PREAMBLE}\n\n{system_prompt}"

        if self.provider == "gemini" and settings.GEMINI_API_KEY:
            try:
                return self._call_gemini(full_system, user_prompt)
            except Exception as e:
                logger.error("Gemini API call failed (%s). Falling back to resilient mock generation.", type(e).__name__)
                return self._generate_mock(user_prompt)

        elif self.provider == "openai" and settings.OPENAI_API_KEY:
            try:
                return self._call_openai(full_system, user_prompt)
            except Exception as e:
                logger.error("OpenAI API call failed (%s). Falling back to resilient mock generation.", type(e).__name__)
                return self._generate_mock(user_prompt)

        return self._generate_mock(user_prompt)

    def _call_gemini(self, system_prompt: str, user_prompt: str) -> str:
        model_name = self.model if "gemini" in self.model else "gemini-2.0-flash"
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent"
        payload = {
            "system_instruction": {"parts": [{"text": system_prompt}]},
            "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
            "generationConfig": {"temperature": 0.6, "maxOutputTokens": 400},
        }
        with httpx.Client(timeout=15.0) as client:
            resp = client.post(url, params={"key": settings.GEMINI_API_KEY}, json=payload)
            resp.raise_for_status()
            data = resp.json()
            return data["candidates"][0]["content"]["parts"][0]["text"].strip()

    def _call_openai(self, system_prompt: str, user_prompt: str) -> str:
        model_name = self.model if "gpt" in self.model else "gpt-4o-mini"
        url = "https://api.openai.com/v1/chat/completions"
        headers = {"Authorization": f"Bearer {settings.OPENAI_API_KEY}", "Content-Type": "application/json"}
        payload = {
            "model": model_name,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": 0.6,
            "max_tokens": 400,
        }
        with httpx.Client(timeout=15.0) as client:
            resp = client.post(url, headers=headers, json=payload)
            resp.raise_for_status()
            data = resp.json()
            return data["choices"][0]["message"]["content"].strip()

    def _generate_mock(self, user_prompt: str) -> str:
        """Deterministic, compassionate, CBT/DBT-inspired fallback without simulated sentience."""
        lower = user_prompt.lower()

        if any(k in lower for k in ["exhaust", "burnout", "drained", "tired"]):
            return (
                "It sounds like you have been carrying an immense workload and emotional weight, "
                "and your energy is running low. Please give yourself permission to pause without demanding "
                "productivity right this minute. As an AI wellness companion, I encourage you to take a small, "
                "concrete rest step — such as drinking water or stepping away from screens for five minutes. "
                "What feels like one gentle thing you can do right now?"
            )
        elif any(k in lower for k in ["anxiet", "panic", "scared", "nervous", "heart is pounding", "cannot breathe"]):
            return (
                "When anxiety or panic spikes, physical sensations like a racing heart can feel alarming. "
                "You do not have to solve every worry all at once right now. Let's focus strictly on slowing your breath: "
                "try inhaling slowly for 4 seconds, holding for 4, and exhaling for 4. "
                "Would you like to walk through the 5-4-3-2-1 sensory grounding exercise together?"
            )
        elif any(k in lower for k in ["lonel", "alone", "nobody"]):
            return (
                "Feeling isolated can make ordinary days feel much heavier. While I am an AI tool and not a human friend, "
                "I am here to help you reflect and explore healthy ways to reconnect with people in your life. "
                "Is there someone you trust — a friend, relative, or mentor — you might feel comfortable sending a brief message to today?"
            )
        elif any(k in lower for k in ["grief", "loss", "lost my", "bereavement", "passed away"]):
            return (
                "I am very sorry for your loss. Grief is deeply painful and moves at its own pace, "
                "with no fixed timeline. Every wave of sorrow you feel is a natural human response to losing someone important. "
                "If you wish, you can share what you're navigating today, or consider reaching out to supportive family or a grief counselor."
            )
        else:
            return (
                "Thank you for sharing what is on your mind. Putting difficult thoughts into words is a constructive step. "
                "As an AI wellness companion, I am here to help you reflect calmly or explore non-clinical grounding tools. "
                "What would feel most helpful right now — unpacking a specific worry, trying a breathing exercise, or logging how you feel?"
            )


llm = LLMProvider()
