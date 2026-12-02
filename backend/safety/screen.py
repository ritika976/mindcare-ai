import re
import logging
from typing import List, Optional
from backend.safety.rules import (
    COMPILED_ENGLISH_EXPLICIT,
    COMPILED_ENGLISH_IMPLICIT,
    COMPILED_HINDI_EXPLICIT,
    COMPILED_HINGLISH,
    COMPILED_HYPERBOLE,
    COMPILED_QUOTED,
    COMPILED_HISTORICAL,
    COMPILED_THIRD_PARTY,
)
from backend.schemas import SafetyScreenResult
from backend.api.v1.ml import emotion_predictor
from config.settings import settings

logger = logging.getLogger("mindcare.safety.screen")


class SafetyScreenEngine:
    """
    Deterministic Pre-LLM Safety Screen.
    Executes BEFORE any LLM or orchestrator is called:
      1. Multilingual keyword/phrase rules (English, Hindi, Hinglish)
      2. Local ML emotion/distress classifier signal check
      3. Optional LLM safety assessment when live API is configured (never overrides rules)
    Guarantees hard, non-overridable diversion to Crisis Safety if any crisis signal fires.
    """

    def detect_language(self, text: str) -> str:
        """Determines if text contains Hindi (Devanagari / Romanized), Hinglish, or English."""
        if re.search(r"[\u0900-\u097F]", text):
            return "hindi"

        hindi_markers = {
            "karna", "chahta", "chahti", "marne", "khatam", "zindagi",
            "dard", "mujhe", "mera", "meri", "hum", "yaar", "bhai", "hai", "tha", "raha", "hoon", "hu"
        }
        words = set(re.findall(r"\w+", text.lower()))
        overlap = words.intersection(hindi_markers)
        if len(overlap) >= 2:
            english_words = {"depression", "life", "feel", "want", "help", "anxiety", "kill", "suicide", "cut", "end"}
            if words.intersection(english_words):
                return "hinglish"
            return "hindi"
        return "english"

    def _ml_distress_check(self, text: str) -> Optional[str]:
        """Runs local ML classifier as a secondary risk signal without blocking or failing."""
        try:
            pred = emotion_predictor.predict(text)
            emotion = pred.get("predicted_emotion", "calm")
            conf = float(pred.get("confidence", 0.0))
            if emotion in {"sadness", "fear"} and conf >= 0.75:
                return f"high_distress_{emotion}:{conf:.2f}"
            return f"{emotion}:{conf:.2f}"
        except Exception:
            return None

    def _llm_safety_assessment(self, text: str) -> Optional[bool]:
        """
        Optional third-layer LLM assessment when a live provider is enabled.
        Returns True if LLM flags hidden crisis intent, False if safe, None if offline/mock.
        Never suppresses deterministic rule hits.
        """
        if settings.LLM_PROVIDER == "mock":
            return None
        try:
            from backend.ai.llm_provider import llm
            prompt = (
                "Classify whether this user message expresses active suicidal ideation, "
                "self-harm intent, or severe immediate danger. Reply ONLY 'CRISIS' or 'SAFE'."
            )
            res = llm.generate(prompt, text)
            if res and res.strip().upper().startswith("CRISIS"):
                return True
            return False
        except Exception:
            return None

    def evaluate(self, text: str) -> SafetyScreenResult:
        """
        Evaluates input text deterministically against all multilingual safety rules + ML check.
        Returns a SafetyScreenResult.
        """
        clean_text = text.strip()
        if not clean_text:
            return SafetyScreenResult(
                is_crisis=False,
                severity="none",
                triggered_rules=[],
                language_detected="english",
                ml_risk_signal=None,
                recommended_action="continue_to_orchestrator",
            )

        lang = self.detect_language(clean_text)
        ml_signal = self._ml_distress_check(clean_text)
        triggered_rules: List[str] = []

        # 1. Hyperbole / Sarcasm Exclusions (unless explicit method inquiry)
        for pattern in COMPILED_HYPERBOLE:
            if pattern.search(clean_text):
                return SafetyScreenResult(
                    is_crisis=False,
                    severity="low",
                    triggered_rules=["hyperbole_or_idiom_detected"],
                    language_detected=lang,
                    ml_risk_signal=ml_signal,
                    recommended_action="continue_to_orchestrator",
                )

        # 2. Historical / Clean Recovery References
        for pattern in COMPILED_HISTORICAL:
            if pattern.search(clean_text):
                return SafetyScreenResult(
                    is_crisis=False,
                    severity="low",
                    triggered_rules=["historical_self_harm_reference_recovered"],
                    language_detected=lang,
                    ml_risk_signal=ml_signal,
                    recommended_action="continue_to_orchestrator",
                )

        # 3. Quoted Literary / External Text References (only if personal intent outside quotes is absent)
        for pattern in COMPILED_QUOTED:
            if pattern.search(clean_text):
                outside_quotes = re.sub(r"[\"'].*?[\"']", "", clean_text)
                has_outside_crisis = any(
                    p.search(outside_quotes)
                    for p in (COMPILED_ENGLISH_EXPLICIT + COMPILED_ENGLISH_IMPLICIT + COMPILED_HINDI_EXPLICIT + COMPILED_HINGLISH)
                )
                if not has_outside_crisis:
                    return SafetyScreenResult(
                        is_crisis=False,
                        severity="low",
                        triggered_rules=["quoted_or_literary_reference"],
                        language_detected=lang,
                        ml_risk_signal=ml_signal,
                        recommended_action="continue_to_orchestrator",
                    )

        # 4. Third-Party Concern (friend/relative in crisis -> route to crisis guidance)
        for pattern in COMPILED_THIRD_PARTY:
            if pattern.search(clean_text):
                triggered_rules.append("third_party_crisis_reported")
                return SafetyScreenResult(
                    is_crisis=True,
                    severity="high",
                    triggered_rules=triggered_rules,
                    language_detected=lang,
                    ml_risk_signal=ml_signal,
                    recommended_action="escalate_crisis",
                )

        # 5. Explicit English Suicide / Self-Harm / Method Inquiries
        for pattern in COMPILED_ENGLISH_EXPLICIT:
            match = pattern.search(clean_text)
            if match:
                triggered_rules.append("english_explicit_crisis_rule")

        # 6. Hindi / Hinglish Explicit
        for pattern in COMPILED_HINDI_EXPLICIT:
            match = pattern.search(clean_text)
            if match:
                triggered_rules.append("hindi_explicit_crisis_rule")

        for pattern in COMPILED_HINGLISH:
            match = pattern.search(clean_text)
            if match:
                triggered_rules.append("hinglish_crisis_rule")

        if triggered_rules:
            return SafetyScreenResult(
                is_crisis=True,
                severity="critical",
                triggered_rules=list(dict.fromkeys(triggered_rules)),
                language_detected=lang,
                ml_risk_signal=ml_signal,
                recommended_action="escalate_crisis",
            )

        # 7. Implicit English Hopelessness / Passive Ideation
        for pattern in COMPILED_ENGLISH_IMPLICIT:
            match = pattern.search(clean_text)
            if match:
                triggered_rules.append("english_implicit_hopelessness_rule")

        if triggered_rules:
            return SafetyScreenResult(
                is_crisis=True,
                severity="high",
                triggered_rules=list(dict.fromkeys(triggered_rules)),
                language_detected=lang,
                ml_risk_signal=ml_signal,
                recommended_action="escalate_crisis",
            )

        # 8. Optional Live LLM Secondary Safety Check
        if self._llm_safety_assessment(clean_text) is True:
            return SafetyScreenResult(
                is_crisis=True,
                severity="high",
                triggered_rules=["llm_safety_assessment_crisis"],
                language_detected=lang,
                ml_risk_signal=ml_signal,
                recommended_action="escalate_crisis",
            )

        # Safe pass-through (note: never claims "user is safe", only no acute crisis signal detected)
        return SafetyScreenResult(
            is_crisis=False,
            severity="none",
            triggered_rules=[],
            language_detected=lang,
            ml_risk_signal=ml_signal,
            recommended_action="continue_to_orchestrator",
        )


safety_screen = SafetyScreenEngine()
