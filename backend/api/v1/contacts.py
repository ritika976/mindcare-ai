from typing import List
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from backend.database.session import get_db
from backend.database.models import User
from backend.schemas import (
    EmergencyContactCreate,
    EmergencyContactResponse,
    SOSDispatchResponse,
)
from backend.services.human_support import human_support_service

router = APIRouter(prefix="/api/v1/contacts", tags=["Emergency Contacts & Human Support"])


@router.get("/{username}", response_model=List[EmergencyContactResponse])
def list_emergency_contacts(username: str):
    """Lists user-managed trusted friends/family contacts."""
    return human_support_service.list_contacts(username)


@router.post("/", response_model=EmergencyContactResponse)
def add_emergency_contact(req: EmergencyContactCreate):
    """Adds a trusted emergency contact for the user."""
    return human_support_service.add_contact(
        username=req.username,
        name=req.name,
        relationship_label=req.relationship_label,
        phone_number=req.phone_number,
        is_notified_on_sos=req.is_notified_on_sos,
    )


@router.delete("/{contact_id}")
def remove_emergency_contact(contact_id: int):
    """Deletes a trusted emergency contact."""
    ok = human_support_service.delete_contact(contact_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Emergency contact not found")
    return {"deleted": True, "contact_id": contact_id}


@router.post("/sos/{username}", response_model=SOSDispatchResponse)
def trigger_sos_notification_check(username: str, db: Session = Depends(get_db)):
    """Checks/simulates SOS notification dispatch without falsely claiming real SMS delivery."""
    user = db.query(User).filter(User.username == username).first()
    if not user:
        return SOSDispatchResponse(
            contacts_found=0,
            dispatched=False,
            is_simulated_stub=True,
            message="No user profile or emergency contacts found. Please dial 112 or 14416 directly.",
        )
    res = human_support_service.notify_emergency_contacts(user.id)
    return SOSDispatchResponse(**res)
