from sqlalchemy import Column, String, Text, Integer, ForeignKey, Boolean, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base
import uuid

class Scenario(Base):
    __tablename__ = "scenarios"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    title = Column(String)
    description = Column(Text)
    
    # Foreign Keys
    virtue_id = Column(String, ForeignKey("virtues.id"))
    
    # Scenario metadata
    complexity_level = Column(Integer)  # 1-5 scale of ethical complexity
    literary_source = Column(String)    # Reference to the literary work
    context = Column(String)            # e.g., workplace, family, community
    is_template = Column(Boolean, default=False)  # Is this a template or specific scenario?
    
    # Content fields - these might be better in MongoDB for flexible scenario structures
    # but we'll keep a simple version here for now
    content = Column(Text)  # The scenario narrative
    choices = Column(String)  # JSON array of possible choices
    outcomes = Column(String)  # JSON mapping of choices to outcomes
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    virtue = relationship("Virtue", back_populates="scenarios")
    responses = relationship("ScenarioResponse", back_populates="scenario")
    
class ScenarioResponse(Base):
    __tablename__ = "scenario_responses"
    
    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    
    # Foreign Keys
    user_id = Column(String, ForeignKey("users.id"))
    scenario_id = Column(String, ForeignKey("scenarios.id"))
    
    # Response data
    choices_made = Column(String)  # JSON array of the user's choices
    reflection = Column(Text)      # User's reflection on the scenario
    
    # Analysis data
    virtue_alignment = Column(Integer)  # -5 to 5 scale of alignment with virtue
    insight_score = Column(Integer)     # 0-10 scale of insight demonstrated
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User", back_populates="responses")
    scenario = relationship("Scenario", back_populates="responses")