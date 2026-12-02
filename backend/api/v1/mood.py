from collections import Counter
from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database.session import get_db
from backend.database.models import User, MoodEntry
from backend.schemas import MoodCreateRequest, MoodResponse, MoodAnalyticsResponse

router = APIRouter(prefix="/api/v1/mood", tags=["Mood & Analytics"])


def _get_or_create_user(db: Session, username: str) -> User:
    user = db.query(User).filter(User.username == username).first()
    if not user:
        user = User(username=username, has_consented_memory=False)
        db.add(user)
        db.commit()
        db.refresh(user)
    return user


@router.post("/", response_model=MoodResponse)
def log_mood(req: MoodCreateRequest, db: Session = Depends(get_db)):
    """Logs a daily mood entry with intensity (1-10) and optional note."""
    user = _get_or_create_user(db, req.username)
    entry = MoodEntry(
        user_id=user.id,
        mood=req.mood,
        intensity=req.intensity,
        note=req.note,
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry


@router.get("/{username}", response_model=List[MoodResponse])
def get_mood_history(username: str, db: Session = Depends(get_db)):
    """Returns mood history for the given user (most recent first)."""
    user = db.query(User).filter(User.username == username).first()
    if not user:
        return []
    return (
        db.query(MoodEntry)
        .filter(MoodEntry.user_id == user.id)
        .order_by(MoodEntry.timestamp.desc())
        .limit(50)
        .all()
    )


@router.get("/{username}/analytics", response_model=MoodAnalyticsResponse)
def get_mood_analytics(username: str, db: Session = Depends(get_db)):
    """Aggregates mood distribution and trajectory over time."""
    user = db.query(User).filter(User.username == username).first()
    if not user:
        return MoodAnalyticsResponse(
            username=username,
            total_entries=0,
            average_intensity=0.0,
            mood_counts={},
            recent_trend=[],
        )

    entries = (
        db.query(MoodEntry)
        .filter(MoodEntry.user_id == user.id)
        .order_by(MoodEntry.timestamp.asc())
        .all()
    )
    if not entries:
        return MoodAnalyticsResponse(
            username=username,
            total_entries=0,
            average_intensity=0.0,
            mood_counts={},
            recent_trend=[],
        )

    counts = dict(Counter(e.mood for e in entries))
    avg_intensity = round(sum(e.intensity for e in entries) / len(entries), 2)
    trend = [
        {
            "timestamp": e.timestamp.isoformat(),
            "mood": e.mood,
            "intensity": e.intensity,
        }
        for e in entries[-20:]
    ]
    return MoodAnalyticsResponse(
        username=username,
        total_entries=len(entries),
        average_intensity=avg_intensity,
        mood_counts=counts,
        recent_trend=trend,
    )
