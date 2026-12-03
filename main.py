import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.config import settings, is_ai_configured, get_active_ai_provider
from backend.app.database import init_db
from backend.app.routers import (
    auth, voice_assistant, hazards, traffic_signal,
    emergency, hardware, navigation
)

logging.basicConfig(
    level=logging.INFO if not settings.DEBUG else logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("pathubuddy")

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Initialize Database
    logger.info("Initializing PathuBuddy database...")
    init_db()
    ai_status = "CONFIGURED (" + get_active_ai_provider() + ")" if is_ai_configured() else "UNCONFIGURED (keys missing in .env)"
    logger.info(f"AI Engine status: {ai_status}")
    logger.info("PathuBuddy backend initialized successfully.")
    yield
    # Shutdown
    logger.info("PathuBuddy backend shutting down...")

app = FastAPI(
    title="PathuBuddy Backend",
    description="Beyond Sight, Towards Safety. Conversational AI Voice Assistant and Smart Blind Navigation System.",
    version="1.0.0",
    lifespan=lifespan
)

# Enable CORS for frontend development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include all API routers
app.include_router(auth.router)
app.include_router(voice_assistant.router)
app.include_router(hazards.router)
app.include_router(traffic_signal.router)
app.include_router(emergency.router)
app.include_router(hardware.router)
app.include_router(navigation.router)

@app.get("/")
def root():
    return {
        "app_name": "PathuBuddy",
        "tagline": "Beyond Sight, Towards Safety",
        "status": "online",
        "ai_provider": get_active_ai_provider(),
        "ai_configured": is_ai_configured(),
        "docs_url": "/docs"
    }

@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "ai_provider": get_active_ai_provider(),
        "ai_ready": is_ai_configured(),
        "database": "sqlite_connected"
    }
