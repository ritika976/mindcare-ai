import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config.settings import settings
from backend.database.session import engine, Base
from backend.safety.crisis_workflow import load_crisis_resources
from backend.schemas import EmotionPredictionRequest, EmotionPredictionResponse
from backend.api.v1.ml import emotion_predictor
from backend.api.v1.chat import router as chat_router
from backend.api.v1.mood import router as mood_router
from backend.api.v1.memory import router as memory_router
from backend.api.v1.contacts import router as contacts_router
from backend.api.v1.settings import router as settings_router

logging.basicConfig(
    level=logging.INFO if not settings.DEBUG else logging.WARNING,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("mindcare")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Initializing database schema...")
    Base.metadata.create_all(bind=engine)
    logger.info("MindCare AI initialized successfully.")
    yield


app = FastAPI(
    title="MindCare AI",
    description="Agentic AI mental wellness companion with deterministic safety and emotional intelligence.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)
app.include_router(mood_router)
app.include_router(memory_router)
app.include_router(contacts_router)
app.include_router(settings_router)


@app.get("/")
def root():
    return {
        "name": "MindCare AI Backend",
        "status": "online",
        "environment": settings.ENVIRONMENT,
        "disclaimer": (
            "MindCare AI is an educational/wellness prototype and does not provide "
            "clinical diagnosis or psychiatric crisis care."
        ),
    }


@app.get("/api/v1/health")
def health_check():
    return {
        "status": "healthy",
        "llm_provider": settings.LLM_PROVIDER,
        "database": "postgresql" if "postgres" in settings.DATABASE_URL else "sqlite_ready",
    }


@app.get("/api/v1/crisis-resources")
def get_crisis_resources():
    return load_crisis_resources()


@app.post("/api/v1/ml/predict-emotion", response_model=EmotionPredictionResponse)
def predict_emotion(req: EmotionPredictionRequest):
    """Predicts emotion category and confidence value from text."""
    result = emotion_predictor.predict(req.text)
    return EmotionPredictionResponse(
        text=result["text"],
        predicted_emotion=result["predicted_emotion"],
        confidence=result["confidence"],
        probabilities=result["probabilities"],
    )
