from sqlalchemy import Column, String, Integer, Float, ForeignKey, DateTime, Text
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base
import uuid

class Progress(Base):
    __tablename__ = "progress"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    
    # Foreign Keys
    user_id = Column(String, ForeignKey("users.id"))
    virtue_id = Column(String, ForeignKey("virtues.id"))
    
    # Progress metrics
    engagement_level = Column(Integer)  # Number of scenarios completed
    average_alignment = Column(Float)   # Average virtue alignment score
    current_level = Column(Integer)     # Current difficulty/complexity level
    insights_count = Column(Integer)    # Number of insights recorded
    
    # Additional data
    notes = Column(Text)  # User or system notes on progress
    
    # Timestamps
    last_activity = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="progress")
    virtue = relationship("app.models.virtue.virtue.Virtue", back_populates="progress")

class Insight(Base):
    __tablename__ = "insights"
    
    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    
    # Foreign Keys
    progress_id = Column(String, ForeignKey("progress.id"))
    response_id = Column(String, ForeignKey("scenario_responses.id"))
    
    # Insight data
    content = Column(Text)  # The insight text
    source = Column(String)  # User-generated or system-identified
    virtue_relevance = Column(String)  # Which aspects of the virtue this relates to
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())