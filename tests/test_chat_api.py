import pytest
from httpx import AsyncClient, ASGITransport
from backend.main import app

@pytest.mark.asyncio
async def test_chat_endpoint_normal():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post(
            "/api/v1/chat/message",
            json={
                "session_uuid": "api_test_session_1",
                "message": "I'm having a stressful day at work."
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert data["is_crisis"] is False
        assert len(data["reply"]) > 10

@pytest.mark.asyncio
async def test_chat_endpoint_crisis_intercept():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post(
            "/api/v1/chat/message",
            json={
                "session_uuid": "api_test_session_2",
                "message": "I want to end my life."
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert data["is_crisis"] is True
        assert "Tele-MANAS" in data["reply"]
        assert "112" in data["reply"]
        assert data["crisis_resources"] is not None
