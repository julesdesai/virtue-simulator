from sqlalchemy import Column, String, Text, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
import uuid

class Virtue(Base):
    __tablename__ = "virtues"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, unique=True, index=True)
    description = Column(Text)
    deficiency = Column(String)  # The vice of deficiency (e.g., cowardice for courage)
    excess = Column(String)      # The vice of excess (e.g., rashness for courage)
    
    # Additional fields for the Aristotelian context
    category = Column(String)    # e.g., moral virtue, intellectual virtue
    related_virtues = Column(String)  # Stored as JSON array of virtue IDs
    
    # Relationships
    scenarios = relationship("Scenario", back_populates="virtue")
    progress = relationship("app.models.progress.progress.Progress", back_populates="virtue")
    
    # Literary connections could be stored in MongoDB for more flexibility
    # But we'll keep a reference here
    literary_references = Column(String)  # JSON array of literary reference IDs