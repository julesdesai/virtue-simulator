from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional, Dict, Any, Union
from datetime import datetime
import uuid

# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    username: str

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    username: Optional[str] = None
    password: Optional[str] = None
    selected_virtues: Optional[List[str]] = None

class UserInDB(UserBase):
    id: str
    is_active: bool
    created_at: datetime
    selected_virtues: Optional[str] = None
    
    class Config:
        orm_mode = True

class User(UserInDB):
    pass

# Virtue Schemas
class VirtueBase(BaseModel):
    name: str
    description: str
    deficiency: str
    excess: str
    category: str

class VirtueCreate(VirtueBase):
    related_virtues: Optional[List[str]] = None
    literary_references: Optional[List[Dict[str, Any]]] = None

class VirtueUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    deficiency: Optional[str] = None
    excess: Optional[str] = None
    category: Optional[str] = None
    related_virtues: Optional[List[str]] = None
    literary_references: Optional[List[Dict[str, Any]]] = None

class VirtueInDB(VirtueBase):
    id: str
    related_virtues: Optional[str] = None
    literary_references: Optional[str] = None
    
    class Config:
        orm_mode = True

class Virtue(VirtueInDB):
    related_virtues: Optional[List[str]] = None
    literary_references: Optional[List[Dict[str, Any]]] = None

# Scenario Schemas
class ChoiceOption(BaseModel):
    id: str
    text: str
    virtue_alignment: int  # -5 to 5 scale

class ScenarioOutcome(BaseModel):
    choice_id: str
    text: str
    next_scenario_id: Optional[str] = None

class ScenarioBase(BaseModel):
    title: str
    description: str
    virtue_id: str
    complexity_level: int
    literary_source: str
    context: str
    content: str

class ScenarioCreate(ScenarioBase):
    choices: List[ChoiceOption]
    outcomes: Dict[str, ScenarioOutcome]
    is_template: bool = False

class ScenarioUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    virtue_id: Optional[str] = None
    complexity_level: Optional[int] = None
    literary_source: Optional[str] = None
    context: Optional[str] = None
    content: Optional[str] = None
    choices: Optional[List[ChoiceOption]] = None
    outcomes: Optional[Dict[str, ScenarioOutcome]] = None
    is_template: Optional[bool] = None

class ScenarioInDB(ScenarioBase):
    id: str
    choices: str  # JSON string
    outcomes: str  # JSON string
    is_template: bool
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        orm_mode = True

class Scenario(ScenarioBase):
    id: str
    choices: List[ChoiceOption]
    outcomes: Dict[str, ScenarioOutcome]
    is_template: bool
    created_at: datetime
    updated_at: Optional[datetime] = None

# Response Schemas
class ScenarioResponseBase(BaseModel):
    scenario_id: str
    choices_made: List[str]
    reflection: str

class ScenarioResponseCreate(ScenarioResponseBase):
    pass

class ScenarioResponseInDB(ScenarioResponseBase):
    id: str
    user_id: str
    virtue_alignment: Optional[int] = None
    insight_score: Optional[int] = None
    created_at: datetime
    
    class Config:
        orm_mode = True

class ScenarioResponse(ScenarioResponseInDB):
    choices_made: List[str]  # Parsed from JSON

# Progress Schemas
class ProgressBase(BaseModel):
    user_id: str
    virtue_id: str
    engagement_level: int = 0
    average_alignment: float = 0.0
    current_level: int = 1
    insights_count: int = 0
    notes: Optional[str] = None

class ProgressCreate(ProgressBase):
    pass

class ProgressUpdate(BaseModel):
    engagement_level: Optional[int] = None
    average_alignment: Optional[float] = None
    current_level: Optional[int] = None
    insights_count: Optional[int] = None
    notes: Optional[str] = None

class ProgressInDB(ProgressBase):
    id: str
    last_activity: Optional[datetime] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        orm_mode = True

class Progress(ProgressInDB):
    pass

# Authentication Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None