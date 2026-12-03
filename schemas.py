from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
import datetime

# --- AUTH SCHEMAS ---
class UserRegister(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=6)
    full_name: str = Field(..., min_length=1)
    age: Optional[int] = Field(None, ge=1, le=120)
    phone_number: Optional[str] = None
    address: Optional[str] = None
    preferred_language: str = Field("en", pattern="^(en|ta|ml)$")

class UserLogin(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: int
    username: str
    full_name: str
    preferred_language: str

class UserProfileResponse(BaseModel):
    id: int
    username: str
    full_name: str
    age: Optional[int] = None
    phone_number: Optional[str] = None
    address: Optional[str] = None
    preferred_language: str
    created_at: datetime.datetime

    class Config:
        from_attributes = True

# --- PREFERENCES SCHEMAS ---
class PreferencesUpdate(BaseModel):
    high_contrast: Optional[bool] = None
    dark_mode: Optional[bool] = None
    large_text: Optional[bool] = None
    voice_speed: Optional[float] = Field(None, ge=0.5, le=2.0)
    voice_pitch: Optional[float] = Field(None, ge=0.5, le=2.0)
    preferred_language: Optional[str] = Field(None, pattern="^(en|ta|ml)$")
    obstacle_threshold_cm: Optional[float] = Field(None, ge=20.0, le=400.0)
    drop_threshold_cm: Optional[float] = Field(None, ge=15.0, le=200.0)
    drop_baseline_cm: Optional[float] = Field(None, ge=5.0, le=100.0)
    hazard_alert_radius_m: Optional[float] = Field(None, ge=5.0, le=100.0)

class PreferencesResponse(BaseModel):
    high_contrast: bool
    dark_mode: bool
    large_text: bool
    voice_speed: float
    voice_pitch: float
    preferred_language: str
    obstacle_threshold_cm: float
    drop_threshold_cm: float
    drop_baseline_cm: float
    hazard_alert_radius_m: float

    class Config:
        from_attributes = True

# --- VOICE ASSISTANT SCHEMAS ---
class ChatMessageItem(BaseModel):
    role: str # user, assistant, system
    content: str
    created_at: Optional[datetime.datetime] = None

class VoiceChatRequest(BaseModel):
    session_id: Optional[int] = None
    user_id: Optional[int] = None
    message: str = Field(..., min_length=1)
    language: str = Field("en", pattern="^(en|ta|ml)$")
    current_lat: Optional[float] = None
    current_lng: Optional[float] = None

class VoiceChatResponse(BaseModel):
    session_id: int
    reply_text: str
    spoken_text: str
    language: str
    provider: str
    is_fallback: bool
    suggested_actions: Optional[List[str]] = []

class SessionHistoryResponse(BaseModel):
    session_id: int
    title: str
    language: str
    messages: List[ChatMessageItem]

# --- HAZARD SCHEMAS ---
class HazardCreate(BaseModel):
    latitude: float
    longitude: float
    gps_accuracy: Optional[float] = None
    hazard_type: str = Field(..., pattern="^(pothole|road_drop|broken_pavement|known_obstacle|other)$")
    description: Optional[str] = None
    severity: Optional[str] = "medium"
    is_demo: Optional[bool] = False

class HazardResponse(BaseModel):
    id: int
    latitude: float
    longitude: float
    gps_accuracy: Optional[float] = None
    hazard_type: str
    description: Optional[str] = None
    severity: str
    is_resolved: bool
    is_demo: bool
    distance_meters: Optional[float] = None
    created_at: datetime.datetime

    class Config:
        from_attributes = True

class ProximityCheckRequest(BaseModel):
    latitude: float
    longitude: float
    gps_accuracy: Optional[float] = None
    radius_meters: Optional[float] = 20.0
    language: Optional[str] = "en"

class ProximityAlert(BaseModel):
    hazard_id: int
    hazard_type: str
    description: Optional[str] = None
    distance_meters: float
    spoken_warning: str
    severity: str

class ProximityCheckResponse(BaseModel):
    alerts: List[ProximityAlert]
    user_latitude: float
    user_longitude: float
    accuracy_ok: bool
    accuracy_warning: Optional[str] = None

# --- TRAFFIC SIGNAL SCHEMAS ---
class TrafficSignalDetectResponse(BaseModel):
    status: str # "red_detected", "green_detected", "yellow_detected", "not_detected", "uncertain"
    signal_color: Optional[str] = None # "red", "green", "yellow", None
    confidence: float
    spoken_guidance: str
    critical_safety_notice: str
    details: Dict[str, Any]
    language: str

# --- EMERGENCY & SOS SCHEMAS ---
class EmergencyContactCreate(BaseModel):
    name: str = Field(..., min_length=1)
    relationship_type: str = Field(..., min_length=1)
    phone_number: str = Field(..., min_length=3)
    priority: int = Field(1, ge=1, le=3)
    is_sos_active: bool = True

class EmergencyContactResponse(BaseModel):
    id: int
    name: str
    relationship_type: str
    phone_number: str
    priority: int
    is_sos_active: bool

    class Config:
        from_attributes = True

class SOSTriggerRequest(BaseModel):
    user_id: Optional[int] = None
    trigger_source: str = "voice" # voice, screen_button, hardware_stick, hotkey
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    gps_accuracy: Optional[float] = None
    is_test_mode: bool = False
    language: str = "en"

class SOSTriggerResponse(BaseModel):
    event_id: int
    status: str # "confirmed", "test_mode", "dispatched", "failed"
    is_test_mode: bool
    spoken_message: str
    dialer_url: Optional[str] = None
    sms_url: Optional[str] = None
    emergency_text: str
    notified_contacts: List[str]
    coordinates: Optional[Dict[str, float]] = None

# --- HARDWARE TELEMETRY SCHEMAS ---
class HardwareTelemetry(BaseModel):
    device_id: str
    front_distance_cm: float
    ground_distance_cm: float
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    battery_level: Optional[float] = 100.0
    sos_pressed: bool = False
    is_simulation: bool = False

class HardwareCalibrationRequest(BaseModel):
    ground_distance_cm: float

class HardwareStatusResponse(BaseModel):
    connected: bool
    device_id: Optional[str] = None
    is_simulation: bool
    front_distance_cm: Optional[float] = None
    ground_distance_cm: Optional[float] = None
    battery_level: Optional[float] = None
    obstacle_detected: bool
    pothole_drop_detected: bool
    obstacle_warning: Optional[str] = None
    drop_warning: Optional[str] = None
    last_updated: Optional[str] = None
