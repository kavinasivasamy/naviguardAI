import datetime
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from backend.app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(150), nullable=False)
    age = Column(Integer, nullable=True)
    phone_number = Column(String(30), nullable=True)
    address = Column(String(255), nullable=True)
    preferred_language = Column(String(10), default="en") # en, ta, ml
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    # Relationships
    contacts = relationship("EmergencyContact", back_populates="user", cascade="all, delete-orphan")
    hazards = relationship("SavedHazard", back_populates="user", cascade="all, delete-orphan")
    sessions = relationship("ConversationSession", back_populates="user", cascade="all, delete-orphan")
    sos_events = relationship("SOSEvent", back_populates="user", cascade="all, delete-orphan")
    preferences = relationship("UserPreference", back_populates="user", uselist=False, cascade="all, delete-orphan")


class EmergencyContact(Base):
    __tablename__ = "emergency_contacts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    name = Column(String(100), nullable=False)
    relationship_type = Column(String(50), nullable=False) # e.g. Mother, Brother, Caregiver
    phone_number = Column(String(30), nullable=False)
    priority = Column(Integer, default=1) # 1 = highest, 2, 3
    is_sos_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    user = relationship("User", back_populates="contacts")


class SavedHazard(Base):
    __tablename__ = "saved_hazards"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    gps_accuracy = Column(Float, nullable=True)
    hazard_type = Column(String(50), nullable=False) # pothole, road_drop, broken_pavement, known_obstacle, other
    description = Column(String(255), nullable=True)
    severity = Column(String(20), default="medium") # low, medium, high, critical
    is_resolved = Column(Boolean, default=False)
    is_demo = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    user = relationship("User", back_populates="hazards")


class NavigationSession(Base):
    __tablename__ = "navigation_sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    start_time = Column(DateTime, default=datetime.datetime.utcnow)
    end_time = Column(DateTime, nullable=True)
    start_lat = Column(Float, nullable=True)
    start_lng = Column(Float, nullable=True)
    end_lat = Column(Float, nullable=True)
    end_lng = Column(Float, nullable=True)
    total_distance_meters = Column(Float, default=0.0)
    hazards_avoided = Column(Integer, default=0)
    session_notes = Column(Text, nullable=True)


class ConversationSession(Base):
    __tablename__ = "conversation_sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    title = Column(String(150), default="New Voice Conversation")
    language = Column(String(10), default="en")
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    user = relationship("User", back_populates="sessions")
    messages = relationship("ConversationMessage", back_populates="session", cascade="all, delete-orphan", order_by="ConversationMessage.id")


class ConversationMessage(Base):
    __tablename__ = "conversation_messages"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("conversation_sessions.id"), nullable=False)
    role = Column(String(20), nullable=False) # user, assistant, system
    content = Column(Text, nullable=False)
    language = Column(String(10), default="en")
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    session = relationship("ConversationSession", back_populates="messages")


class SOSEvent(Base):
    __tablename__ = "sos_events"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    trigger_source = Column(String(50), default="voice") # voice, screen_button, hardware_stick, hotkey
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    gps_accuracy = Column(Float, nullable=True)
    address = Column(String(255), nullable=True)
    message_sent = Column(Text, nullable=True)
    contact_notified = Column(String(100), nullable=True)
    status = Column(String(50), default="initiated") # initiated, dispatched, test_mode, cancelled
    is_test_mode = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    user = relationship("User", back_populates="sos_events")


class UserPreference(Base):
    __tablename__ = "user_preferences"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    high_contrast = Column(Boolean, default=False)
    dark_mode = Column(Boolean, default=True)
    large_text = Column(Boolean, default=False)
    voice_speed = Column(Float, default=1.0) # 0.7 to 1.5
    voice_pitch = Column(Float, default=1.0)
    preferred_language = Column(String(10), default="en")
    obstacle_threshold_cm = Column(Float, default=80.0)
    drop_threshold_cm = Column(Float, default=35.0)
    drop_baseline_cm = Column(Float, default=20.0)
    hazard_alert_radius_m = Column(Float, default=20.0)

    user = relationship("User", back_populates="preferences")


class HardwareDevice(Base):
    __tablename__ = "hardware_devices"

    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(String(100), unique=True, nullable=False)
    device_name = Column(String(100), default="Smart Blind Stick ESP32")
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    is_connected = Column(Boolean, default=False)
    battery_level = Column(Float, default=100.0)
    firmware_version = Column(String(50), default="1.0.0")
    last_heartbeat = Column(DateTime, nullable=True)
    front_distance_cm = Column(Float, nullable=True)
    ground_distance_cm = Column(Float, nullable=True)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
