import logging
from typing import Dict, Any
from backend.api.v1.ml import emotion_predictor

logger = logging.getLogger("mindcare.agents.emotion")

class EmotionAgent:
    """
    Emotion Analysis Agent.
    Utilizes the trained TF-IDF + Classifier model to identify emotional nuances
    (joy, sadness, anger, fear, love, surprise) and assess emotional intensity.
    """

    def process(self, text: str) -> Dict[str, Any]:
        prediction = emotion_predictor.predict(text)
        logger.info(f"Emotion detected: '{prediction['predicted_emotion']}' (confidence: {prediction['confidence']})")
        return {
            "agent": "emotion_agent",
            "predicted_emotion": prediction["predicted_emotion"],
            "confidence": prediction["confidence"],
            "probabilities": prediction["probabilities"]
        }

emotion_agent = EmotionAgent()
