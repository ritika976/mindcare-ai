import pytest
from httpx import AsyncClient, ASGITransport
from backend.main import app
from backend.api.v1.ml import emotion_predictor

def test_emotion_predictor_local_inference():
    assert emotion_predictor.pipeline is not None
    res = emotion_predictor.predict("I feel so happy and excited today!")
    assert res["predicted_emotion"] == "joy"
    assert res["confidence"] > 0.3
    assert len(res["probabilities"]) == 6

@pytest.mark.asyncio
async def test_predict_emotion_endpoint():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post(
            "/api/v1/ml/predict-emotion",
            json={"text": "I feel so grateful and full of joy"}
        )
        assert response.status_code == 200
        data = response.json()
        assert "predicted_emotion" in data
        assert "confidence" in data
        assert data["confidence"] > 0
