from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.api.endpoints import router as api_router
from app.services.classifier import EmotionClassifier
from app.repository.memory_store import AnalyticsEngine

@asynccontextmanager
async def lifespan(app: FastAPI):
    # STARTUP: Initialize shared state
    app.state.classifier = EmotionClassifier()
    app.state.engine = AnalyticsEngine()
    yield
    # SHUTDOWN: Clean up
    del app.state.classifier
    del app.state.engine

app = FastAPI(lifespan=lifespan, title="NLP Emotion Stream Processor")

# Mount your routes
app.include_router(api_router, prefix="/api/v1")