import uuid
import pytest
from httpx import AsyncClient, ASGITransport
from backend.main import app


@pytest.mark.asyncio
async def test_mood_crud_and_analytics():
    username = f"mood_user_{uuid.uuid4().hex[:6]}"
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        r1 = await client.post(
            "/api/v1/mood/",
            json={"username": username, "mood": "Calm", "intensity": 7, "note": "Good morning walk"},
        )
        assert r1.status_code == 200
        assert r1.json()["mood"] == "Calm"

        r2 = await client.get(f"/api/v1/mood/{username}")
        assert r2.status_code == 200
        assert len(r2.json()) == 1

        r3 = await client.get(f"/api/v1/mood/{username}/analytics")
        assert r3.status_code == 200
        data = r3.json()
        assert data["total_entries"] == 1
        assert data["average_intensity"] == 7.0
        assert data["mood_counts"]["Calm"] == 1


@pytest.mark.asyncio
async def test_memory_consent_edit_export_purge_api():
    username = f"mem_user_{uuid.uuid4().hex[:6]}"
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        # 1. Blocked without consent
        blocked = await client.post(
            "/api/v1/memory/",
            json={"username": username, "memory_text": "Prefer box breathing", "category": "coping_strategy"},
        )
        assert blocked.status_code == 403

        # 2. Grant consent
        consent = await client.post("/api/v1/memory/consent", json={"username": username, "has_consented": True})
        assert consent.status_code == 200
        assert consent.json()["has_consented"] is True

        # 3. Create memory
        created = await client.post(
            "/api/v1/memory/",
            json={"username": username, "memory_text": "Prefer box breathing", "category": "coping_strategy"},
        )
        assert created.status_code == 200
        mem_id = created.json()["memory_id"]

        # 4. Edit memory
        updated = await client.put(
            f"/api/v1/memory/{mem_id}",
            json={"memory_text": "Prefer 4-4-4-4 box breathing", "category": "coping_strategy"},
        )
        assert updated.status_code == 200
        assert "4-4-4-4" in updated.json()["memory_text"]

        # 5. Export memory
        exported = await client.get(f"/api/v1/memory/{username}/export")
        assert exported.status_code == 200
        assert exported.json()["count"] == 1

        # 6. Purge memory
        purged = await client.delete(f"/api/v1/memory/purge/{username}")
        assert purged.status_code == 200
        assert purged.json()["deleted_count"] == 1


@pytest.mark.asyncio
async def test_emergency_contacts_and_honest_sos_stub():
    username = f"sos_user_{uuid.uuid4().hex[:6]}"
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        c = await client.post(
            "/api/v1/contacts/",
            json={
                "username": username,
                "name": "Aarav",
                "relationship_label": "Sibling",
                "phone_number": "9876543210",
                "is_notified_on_sos": True,
            },
        )
        assert c.status_code == 200
        cid = c.json()["id"]

        lst = await client.get(f"/api/v1/contacts/{username}")
        assert lst.status_code == 200
        assert len(lst.json()) == 1

        # Verify SOS check honestly reports simulated stub (never claims SMS sent)
        sos = await client.post(f"/api/v1/contacts/sos/{username}")
        assert sos.status_code == 200
        sos_data = sos.json()
        assert sos_data["is_simulated_stub"] is True
        assert sos_data["dispatched"] is False

        deleted = await client.delete(f"/api/v1/contacts/{cid}")
        assert deleted.status_code == 200


@pytest.mark.asyncio
async def test_system_status_and_llm_fallback_on_api_failure():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        status = await client.get("/api/v1/system/status")
        assert status.status_code == 200
        assert status.json()["ml_model_loaded"] is True

        ml_info = await client.get("/api/v1/system/ml-info")
        assert ml_info.status_code == 200
        assert ml_info.json()["loaded"] is True

        # Switch to gemini without a key and confirm crisis chat still returns safe static response
        await client.post("/api/v1/system/provider", json={"llm_provider": "gemini", "llm_model": "gemini-2.0-flash"})
        crisis = await client.post(
            "/api/v1/chat/message",
            json={"session_uuid": "failover_test", "message": "I want to kill myself tonight."},
        )
        assert crisis.status_code == 200
        assert crisis.json()["is_crisis"] is True
        assert "14416" in crisis.json()["reply"]
        assert "112" in crisis.json()["reply"]

        # Restore mock provider
        await client.post("/api/v1/system/provider", json={"llm_provider": "mock", "llm_model": "mock-empathy-v1"})
