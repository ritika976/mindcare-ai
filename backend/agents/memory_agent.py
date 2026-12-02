import logging
from pathlib import Path
from typing import Dict, Any, List, Optional
from backend.database.session import SessionLocal
from backend.database.models import User, MemoryRecord

logger = logging.getLogger("mindcare.agents.memory")

CHROMA_DIR = Path(__file__).resolve().parent.parent.parent / "chroma_store"


class MemoryAgent:
    """
    Memory Agent.
    Manages consensual, user-authorized long-term memory records using SQLite + Chroma vector store.
    Strict Non-Negotiable Boundary: Memory is NEVER stored without explicit user consent.
    Users can inspect, edit, export, and delete/purge all records at any time.
    """

    def __init__(self):
        self._collection = None
        self._chroma_ready = False
        self._init_chroma()

    def _init_chroma(self) -> None:
        try:
            import chromadb
            CHROMA_DIR.mkdir(parents=True, exist_ok=True)
            client = chromadb.PersistentClient(path=str(CHROMA_DIR))
            self._collection = client.get_or_create_collection(name="mindcare_consensual_memory")
            self._chroma_ready = True
            logger.info("Initialized ChromaDB persistent memory store.")
        except Exception as e:
            self._chroma_ready = False
            logger.warning("ChromaDB unavailable (%s); using SQLite memory storage.", type(e).__name__)

    def _get_or_create_user(self, db, username: str) -> User:
        user = db.query(User).filter(User.username == username).first()
        if not user:
            user = User(username=username, has_consented_memory=False)
            db.add(user)
            db.commit()
            db.refresh(user)
        return user

    def get_consent(self, username: str) -> bool:
        db = SessionLocal()
        try:
            user = db.query(User).filter(User.username == username).first()
            return bool(user and user.has_consented_memory)
        finally:
            db.close()

    def set_consent(self, username: str, has_consented: bool) -> bool:
        db = SessionLocal()
        try:
            user = self._get_or_create_user(db, username)
            user.has_consented_memory = has_consented
            db.commit()
            return user.has_consented_memory
        finally:
            db.close()

    def get_user_memories(self, username: str, query_text: Optional[str] = None) -> List[str]:
        """Retrieves stored memories semantically (via Chroma) or chronologically (via SQLite) if consent is active."""
        db = SessionLocal()
        try:
            user = db.query(User).filter(User.username == username).first()
            if not user or not user.has_consented_memory:
                return []

            if self._chroma_ready and self._collection and query_text:
                try:
                    results = self._collection.query(
                        query_texts=[query_text],
                        n_results=5,
                        where={"username": username},
                    )
                    docs = results.get("documents", [[]])[0]
                    if docs:
                        return docs
                except Exception:
                    pass

            records = db.query(MemoryRecord).filter(MemoryRecord.user_id == user.id).all()
            return [r.memory_text for r in records]
        finally:
            db.close()

    def get_user_memories_detailed(self, username: str) -> List[MemoryRecord]:
        db = SessionLocal()
        try:
            user = db.query(User).filter(User.username == username).first()
            if not user:
                return []
            return (
                db.query(MemoryRecord)
                .filter(MemoryRecord.user_id == user.id)
                .order_by(MemoryRecord.created_at.desc())
                .all()
            )
        finally:
            db.close()

    def store_memory(self, username: str, memory_text: str, category: str = "preference") -> Dict[str, Any]:
        """Saves a memory record strictly if user consent is True."""
        db = SessionLocal()
        try:
            user = self._get_or_create_user(db, username)
            if not user.has_consented_memory:
                return {
                    "stored": False,
                    "reason": "Consent not granted. User has not opted into memory persistence.",
                }

            record = MemoryRecord(
                user_id=user.id,
                category=category,
                memory_text=memory_text,
            )
            db.add(record)
            db.commit()
            db.refresh(record)

            if self._chroma_ready and self._collection:
                try:
                    self._collection.upsert(
                        ids=[f"mem_{record.id}"],
                        documents=[memory_text],
                        metadatas=[{"username": username, "category": category, "record_id": record.id}],
                    )
                except Exception:
                    pass

            return {"stored": True, "memory_id": record.id}
        finally:
            db.close()

    def update_memory(self, memory_id: int, memory_text: str, category: Optional[str] = None) -> Optional[MemoryRecord]:
        db = SessionLocal()
        try:
            record = db.query(MemoryRecord).filter(MemoryRecord.id == memory_id).first()
            if not record:
                return None
            record.memory_text = memory_text
            if category is not None:
                record.category = category
            db.commit()
            db.refresh(record)

            if self._chroma_ready and self._collection:
                try:
                    user = db.query(User).filter(User.id == record.user_id).first()
                    if user:
                        self._collection.upsert(
                            ids=[f"mem_{record.id}"],
                            documents=[record.memory_text],
                            metadatas=[{"username": user.username, "category": record.category, "record_id": record.id}],
                        )
                except Exception:
                    pass

            return record
        finally:
            db.close()

    def delete_memory(self, memory_id: int) -> bool:
        db = SessionLocal()
        try:
            deleted = db.query(MemoryRecord).filter(MemoryRecord.id == memory_id).delete()
            db.commit()
            if deleted and self._chroma_ready and self._collection:
                try:
                    self._collection.delete(ids=[f"mem_{memory_id}"])
                except Exception:
                    pass
            return deleted > 0
        finally:
            db.close()

    def purge_user_memories(self, username: str) -> int:
        """Purges all stored memories for the given user across SQLite and Chroma."""
        db = SessionLocal()
        try:
            user = db.query(User).filter(User.username == username).first()
            if not user:
                return 0
            record_ids = [r.id for r in db.query(MemoryRecord).filter(MemoryRecord.user_id == user.id).all()]
            count = db.query(MemoryRecord).filter(MemoryRecord.user_id == user.id).delete()
            db.commit()

            if record_ids and self._chroma_ready and self._collection:
                try:
                    self._collection.delete(ids=[f"mem_{rid}" for rid in record_ids])
                except Exception:
                    pass
            return count
        finally:
            db.close()


memory_agent = MemoryAgent()
