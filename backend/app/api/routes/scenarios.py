from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
import json

from app.api.schemas.schemas import Scenario, ScenarioCreate, ScenarioResponse, ScenarioResponseCreate
from app.models.scenario.scenario import Scenario as ScenarioModel, ScenarioResponse as ScenarioResponseModel
from app.database import get_db

router = APIRouter()

@router.get("/{scenario_id}", response_model=Scenario)
def get_scenario(scenario_id: str, db: Session = Depends(get_db)):
    # Get scenario by ID
    scenario = db.query(ScenarioModel).filter(ScenarioModel.id == scenario_id).first()
    if not scenario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scenario not found"
        )
    
    return scenario

@router.get("/user", response_model=List[dict])
def get_scenarios_for_user(db: Session = Depends(get_db)):
    # Just return all available scenarios for now
    scenarios = db.query(ScenarioModel).filter(ScenarioModel.is_template == False).all()
    
    # Convert to dict format with correct JSON parsing
    scenario_list = []
    for scenario in scenarios:
        scenario_dict = {
            "id": scenario.id,
            "title": scenario.title,
            "description": scenario.description,
            "virtue_id": scenario.virtue_id,
            "complexity_level": scenario.complexity_level,
            "literary_source": scenario.literary_source,
            "context": scenario.context,
            "content": scenario.content,
            "choices": json.loads(scenario.choices) if isinstance(scenario.choices, str) else scenario.choices,
            "outcomes": json.loads(scenario.outcomes) if isinstance(scenario.outcomes, str) else scenario.outcomes,
            "is_template": scenario.is_template,
        }
        scenario_list.append(scenario_dict)
    
    return scenario_list

@router.get("/virtue/{virtue_id}", response_model=List[Scenario])
def get_scenarios_by_virtue(virtue_id: str, db: Session = Depends(get_db)):
    # Get scenarios for a specific virtue
    scenarios = db.query(ScenarioModel).filter(
        ScenarioModel.virtue_id == virtue_id,
        ScenarioModel.is_template == False
    ).all()
    
    return scenarios

@router.post("/{scenario_id}/response", response_model=ScenarioResponse, status_code=status.HTTP_201_CREATED)
def create_scenario_response(
    scenario_id: str, 
    response: ScenarioResponseCreate, 
    db: Session = Depends(get_db)
):
    # Check if scenario exists
    scenario = db.query(ScenarioModel).filter(ScenarioModel.id == scenario_id).first()
    if not scenario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scenario not found"
        )
    
    # Create new response
    # In a real implementation, get the user ID from the token
    # For now, use a placeholder user ID
    user_id = "placeholder_user_id"
    
    db_response = ScenarioResponseModel(
        user_id=user_id,
        scenario_id=scenario_id,
        choices_made=json.dumps(response.choices_made),
        reflection=response.reflection
    )
    
    db.add(db_response)
    db.commit()
    db.refresh(db_response)
    
    return db_response

@router.get("/responses/{response_id}", response_model=ScenarioResponse)
def get_response(response_id: str, db: Session = Depends(get_db)):
    # Get response by ID
    response = db.query(ScenarioResponseModel).filter(ScenarioResponseModel.id == response_id).first()
    if not response:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Response not found"
        )
    
    return response

@router.put("/responses/{response_id}", response_model=ScenarioResponse)
def update_response(
    response_id: str, 
    response_data: dict, 
    db: Session = Depends(get_db)
):
    # Get response by ID
    db_response = db.query(ScenarioResponseModel).filter(ScenarioResponseModel.id == response_id).first()
    if not db_response:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Response not found"
        )
    
    # Update reflection
    if "reflection" in response_data:
        db_response.reflection = response_data["reflection"]
    
    db.commit()
    db.refresh(db_response)
    
    return db_response