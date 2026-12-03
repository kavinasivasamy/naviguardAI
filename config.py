import os
os.environ["SQLALCHEMY_DISABLE_CEXT"] = "1"
from pathlib import Path
from pydantic_settings import BaseSettings
from typing import Optional

# Base directory for backend
BASE_DIR = Path(__file__).resolve().parent.parent

class Settings(BaseSettings):
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = True
    
    # Database
    DATABASE_URL: str = f"sqlite:///{BASE_DIR}/naviguard.db"
    
    # Auth
    JWT_SECRET: str = "naviguard_ai_secure_development_secret_2026"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 43200
    
    # AI Providers
    AI_PROVIDER: str = "gemini"  # gemini, openai, groq, ollama
    GEMINI_API_KEY: Optional[str] = None
    GEMINI_MODEL: str = "gemini-1.5-flash"
    
    OPENAI_API_KEY: Optional[str] = None
    OPENAI_MODEL: str = "gpt-4o-mini"
    
    GROQ_API_KEY: Optional[str] = None
    GROQ_MODEL: str = "llama-3.1-8b-instant"
    
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3.2"
    
    # Sensor Thresholds
    OBSTACLE_THRESHOLD_CM: float = 80.0
    DROP_THRESHOLD_CM: float = 35.0
    DROP_BASELINE_CM: float = 20.0
    HAZARD_ALERT_RADIUS_METERS: float = 20.0
    
    # SMS (Optional)
    TWILIO_ACCOUNT_SID: Optional[str] = None
    TWILIO_AUTH_TOKEN: Optional[str] = None
    TWILIO_FROM_NUMBER: Optional[str] = None

    class Config:
        env_file = str(BASE_DIR / ".env")
        env_file_encoding = "utf-8"
        extra = "ignore"

settings = Settings()

def get_active_ai_provider() -> str:
    """Return active provider that has an API key configured, or default."""
    if settings.AI_PROVIDER == "gemini" and settings.GEMINI_API_KEY:
        return "gemini"
    if settings.AI_PROVIDER == "openai" and settings.OPENAI_API_KEY:
        return "openai"
    if settings.AI_PROVIDER == "groq" and settings.GROQ_API_KEY:
        return "groq"
    if settings.AI_PROVIDER == "ollama":
        return "ollama"
    
    # Check if any key is set as fallback
    if settings.GEMINI_API_KEY:
        return "gemini"
    if settings.OPENAI_API_KEY:
        return "openai"
    if settings.GROQ_API_KEY:
        return "groq"
    
    return settings.AI_PROVIDER

def is_ai_configured() -> bool:
    """Check if the currently active AI provider has credentials."""
    prov = get_active_ai_provider()
    if prov == "gemini":
        return bool(settings.GEMINI_API_KEY and len(settings.GEMINI_API_KEY.strip()) > 5)
    elif prov == "openai":
        return bool(settings.OPENAI_API_KEY and len(settings.OPENAI_API_KEY.strip()) > 5)
    elif prov == "groq":
        return bool(settings.GROQ_API_KEY and len(settings.GROQ_API_KEY.strip()) > 5)
    elif prov == "ollama":
        return True
    return False
