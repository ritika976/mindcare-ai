from typing import List
from fastapi import APIRouter, HTTPException
from backend.schemas import (
    MemoryConsentRequest,
    MemoryConsentResponse,
    MemoryCreateRequest,
    MemoryUpdateRequest,
    MemoryResponse,
)
from backend.agents.memory_agent import memory_agent

router = APIRouter(prefix="/api/v1/memory", tags=["Consensual Memory Vault"])


@router.get("/{username}/consent", response_model=MemoryConsentResponse)
def get_consent_status(username: str):
    """Returns whether the user has consented to long-term memory storage."""
    return MemoryConsentResponse(
        username=username,
        has_consented=memory_agent.get_consent(username),
    )


@router.post("/consent", response_model=MemoryConsentResponse)
def set_consent_status(req: MemoryConsentRequest):
    """Updates user's explicit consent for memory storage."""
    updated = memory_agent.set_consent(req.username, req.has_consented)
    return MemoryConsentResponse(username=req.username, has_consented=updated)


@router.get("/{username}", response_model=List[MemoryResponse])
def list_memories(username: str):
    """Lists all stored memories for a user."""
    return memory_agent.get_user_memories_detailed(username)


@router.post("/")
def create_memory(req: MemoryCreateRequest):
    """Creates a memory item strictly if the user has granted consent."""
    res = memory_agent.store_memory(
        username=req.username,
        memory_text=req.memory_text,
        category=req.category,
    )
    if not res.get("stored"):
        raise HTTPException(status_code=403, detail=res.get("reason", "Consent required"))
    return res


@router.put("/{memory_id}", response_model=MemoryResponse)
def update_memory(memory_id: int, req: MemoryUpdateRequest):
    """Allows a user to edit an existing memory record."""
    updated = memory_agent.update_memory(
        memory_id=memory_id,
        memory_text=req.memory_text,
        category=req.category,
    )
    if not updated:
        raise HTTPException(status_code=404, detail="Memory record not found")
    return updated


@router.delete("/{memory_id}")
def delete_single_memory(memory_id: int):
    """Deletes a specific memory record."""
    ok = memory_agent.delete_memory(memory_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Memory record not found")
    return {"deleted": True, "memory_id": memory_id}


@router.delete("/purge/{username}")
def purge_all_memories(username: str):
    """Permanently purges all stored memory records for the user."""
    deleted_count = memory_agent.purge_user_memories(username)
    return {"purged": True, "deleted_count": deleted_count}


@router.get("/{username}/export")
def export_memories(username: str):
    """Exports all user memory records as JSON for full data portability."""
    records = memory_agent.get_user_memories_detailed(username)
    return {
        "username": username,
        "has_consented": memory_agent.get_consent(username),
        "count": len(records),
        "records": [
            {
                "id": r.id,
                "category": r.category,
                "memory_text": r.memory_text,
                "created_at": r.created_at.isoformat(),
            }
            for r in records
        ],
    }
