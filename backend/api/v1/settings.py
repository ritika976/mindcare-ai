from fastapi import APIRouter
from config.settings import settings
from backend.ai.llm_provider import llm
from backend.api.v1.ml import emotion_predictor
from backend.schemas import ProviderSettingsRequest, SystemStatusResponse

router = APIRouter(prefix="/api/v1/system", tags=["System & Settings"])


@router.get("/status", response_model=SystemStatusResponse)
def get_system_status():
    """Returns detailed system health, LLM provider, and ML model metadata."""
    model_name = None
    if emotion_predictor.model_data:
        model_name = emotion_predictor.model_data.get("model_name")

    return SystemStatusResponse(
        status="healthy",
        environment=settings.ENVIRONMENT,
        llm_provider=llm.provider,
        llm_model=llm.model,
        database="postgresql" if "postgres" in settings.DATABASE_URL else "sqlite_ready",
        ml_model_loaded=emotion_predictor.pipeline is not None,
        ml_model_name=model_name,
        vector_memory_backend="chromadb_with_sqlite_persistence",
    )


@router.post("/provider")
def update_llm_provider(req: ProviderSettingsRequest):
    """Switches active LLM provider mode (mock, gemini, openai) for the running session."""
    llm.configure(provider=req.llm_provider, model=req.llm_model)
    return {
        "updated": True,
        "llm_provider": llm.provider,
        "llm_model": llm.model,
    }


@router.get("/ml-info")
def get_ml_model_info():
    """Returns ML model metrics and class metadata from serialized artifact."""
    if not emotion_predictor.model_data:
        return {"loaded": False}
    return {
        "loaded": True,
        "model_name": emotion_predictor.model_data.get("model_name"),
        "classes": emotion_predictor.classes,
        "metrics": emotion_predictor.model_data.get("metrics", {}),
    }
