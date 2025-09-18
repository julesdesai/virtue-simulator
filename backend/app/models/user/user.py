from sqlalchemy import Boolean, Column, String, Integer, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base
import uuid

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    progress = relationship("Progress", back_populates="user")
    responses = relationship("ScenarioResponse", back_populates="user")
    
    # Add any additional user-related fields needed for the virtue ethics system
    selected_virtues = Column(String)  # Stored as JSON string of virtue IDs
    ethical_profile = Column(String)   # Stored as JSON representing the user's ethical profile