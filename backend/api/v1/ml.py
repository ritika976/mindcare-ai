import logging
import joblib
from pathlib import Path
from typing import Dict, Any, Optional
import numpy as np

logger = logging.getLogger("mindcare.ml")

MODEL_PATH = Path(__file__).resolve().parent.parent.parent.parent / "ml" / "models" / "emotion_classifier.joblib"

class EmotionPredictor:
    """Loads serialized emotion classifier and provides inference with confidence scores."""

    def __init__(self):
        self.model_data = None
        self.pipeline = None
        self.classes = []
        self._load_model()

    def _load_model(self):
        if MODEL_PATH.exists():
            try:
                self.model_data = joblib.load(MODEL_PATH)
                self.pipeline = self.model_data["pipeline"]
                self.classes = self.model_data["classes"]
                logger.info(f"Loaded emotion model: {self.model_data.get('model_name')}")
            except Exception as e:
                logger.error(f"Failed to load ML model artifact: {e}")

    def predict(self, text: str) -> Dict[str, Any]:
        """Classifies text emotion, returning label and confidence value."""
        if not self.pipeline:
            self._load_model()

        if not self.pipeline:
            # Resilient fallback if artifact missing
            return {
                "text": text,
                "predicted_emotion": "calm",
                "confidence": 0.50,
                "probabilities": {"calm": 0.50}
            }

        pred_label = self.pipeline.predict([text])[0]

        # Calculate decision confidence
        clf = self.pipeline.named_steps["classifier"]
        confidence = 0.75  # Default confidence
        probabilities = {}

        if hasattr(clf, "predict_proba"):
            probs = self.pipeline.predict_proba([text])[0]
            confidence = float(np.max(probs))
            probabilities = {cls: float(prob) for cls, prob in zip(self.classes, probs)}
        elif hasattr(self.pipeline, "decision_function"):
            decision = self.pipeline.decision_function([text])[0]
            # Softmax on decision function for pseudo-probability
            exp_d = np.exp(decision - np.max(decision))
            probs = exp_d / np.sum(exp_d)
            confidence = float(np.max(probs))
            probabilities = {cls: float(prob) for cls, prob in zip(self.classes, probs)}

        return {
            "text": text,
            "predicted_emotion": str(pred_label),
            "confidence": round(confidence, 4),
            "probabilities": {k: round(v, 4) for k, v in probabilities.items()}
        }

emotion_predictor = EmotionPredictor()
