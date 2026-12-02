import logging
from typing import Dict, Any, List
from backend.database.models import EmergencyContact, User
from backend.database.session import SessionLocal

logger = logging.getLogger("mindcare.services.human_support")


class HumanSupportService:
    """
    Human Support Service (Service, NOT an Agent).
    Manages crisis de-escalation protocol, anonymized escalation session logging,
    and user-managed trusted emergency contact CRUD + notification stubs.
    """

    def log_escalation_event(self, session_id: str, severity: str, triggered_rules: list) -> Dict[str, Any]:
        """
        Logs a crisis escalation event securely.
        Strict Privacy Rule: NEVER logs raw sensitive user message text.
        """
        event_record = {
            "session_id": session_id,
            "severity": severity,
            "rule_count": len(triggered_rules),
            "status": "TRIAGED_TO_CRISIS_WORKFLOW",
        }
        logger.warning(
            "CRISIS ESCALATION LOGGED: session=%s, severity=%s, rule_count=%d",
            session_id,
            severity,
            len(triggered_rules),
        )
        return event_record

    def list_contacts(self, username: str) -> List[EmergencyContact]:
        db = SessionLocal()
        try:
            user = db.query(User).filter(User.username == username).first()
            if not user:
                return []
            return db.query(EmergencyContact).filter(EmergencyContact.user_id == user.id).all()
        finally:
            db.close()

    def add_contact(
        self,
        username: str,
        name: str,
        relationship_label: str,
        phone_number: str,
        is_notified_on_sos: bool = False,
    ) -> EmergencyContact:
        db = SessionLocal()
        try:
            user = db.query(User).filter(User.username == username).first()
            if not user:
                user = User(username=username, has_consented_memory=False)
                db.add(user)
                db.commit()
                db.refresh(user)

            contact = EmergencyContact(
                user_id=user.id,
                name=name,
                relationship_label=relationship_label,
                phone_number=phone_number,
                is_notified_on_sos=is_notified_on_sos,
            )
            db.add(contact)
            db.commit()
            db.refresh(contact)
            return contact
        finally:
            db.close()

    def delete_contact(self, contact_id: int) -> bool:
        db = SessionLocal()
        try:
            deleted = db.query(EmergencyContact).filter(EmergencyContact.id == contact_id).delete()
            db.commit()
            return deleted > 0
        finally:
            db.close()

    def notify_emergency_contacts(self, user_id: int) -> Dict[str, Any]:
        """
        Simulates dispatching emergency SMS alerts to user-designated emergency contacts.
        Non-negotiable safety rule: explicitly marks `is_simulated_stub=True` and never claims
        real emergency services or contacts were actually notified when stubbed.
        """
        db = SessionLocal()
        try:
            contacts = db.query(EmergencyContact).filter(
                EmergencyContact.user_id == user_id,
                EmergencyContact.is_notified_on_sos == True,
            ).all()

            if not contacts:
                return {
                    "contacts_found": 0,
                    "dispatched": False,
                    "is_simulated_stub": True,
                    "message": "No emergency contacts configured with SOS alerts enabled. Please call 112 or 14416 directly.",
                }

            # TODO: Integrate verified Indian SMS gateway / Twilio for real-world delivery (see docs/MOCKS.md)
            for contact in contacts:
                masked = contact.phone_number[-4:] if len(contact.phone_number) >= 4 else "****"
                logger.info("SIMULATED STUB SOS CHECK for contact_id=%d (ending %s)", contact.id, masked)

            return {
                "contacts_found": len(contacts),
                "dispatched": False,
                "is_simulated_stub": True,
                "message": (
                    f"Prototype notice: {len(contacts)} trusted contact(s) are on file, "
                    "but automated SMS delivery is not active in prototype mode. "
                    "No messages were sent — please call your contact, Tele-MANAS (14416), or 112 directly."
                ),
            }
        finally:
            db.close()


human_support_service = HumanSupportService()
