from fastapi import APIRouter, Depends, HTTPException, status, Body
from sqlalchemy.orm import Session
from typing import List, Dict, Any
import json

from app.api.schemas.schemas import Virtue as VirtueSchema
from app.models.virtue.virtue import Virtue as VirtueModel
from app.database import get_db
from app.services.llm_service import llm_service
from app.services.prompt_service import prompt_service

router = APIRouter()

# Function to convert database model to Pydantic schema
def convert_virtue_model_to_schema(virtue_model):
    """Convert a VirtueModel to a VirtueSchema, handling JSON string fields"""
    
    # Parse JSON strings to Python objects
    related_virtues = []
    if virtue_model.related_virtues:
        try:
            related_virtues = json.loads(virtue_model.related_virtues)
        except:
            related_virtues = []
    
    literary_references = []
    if virtue_model.literary_references:
        try:
            literary_references = json.loads(virtue_model.literary_references)
        except:
            literary_references = []
    
    # Create a dictionary with all the model's attributes
    virtue_dict = {
        "id": virtue_model.id,
        "name": virtue_model.name,
        "description": virtue_model.description,
        "deficiency": virtue_model.deficiency,
        "excess": virtue_model.excess,
        "category": virtue_model.category,
        "related_virtues": related_virtues,
        "literary_references": literary_references
    }
    
    return virtue_dict

@router.get("/", response_model=List[VirtueSchema])
def get_all_virtues(db: Session = Depends(get_db)):
    # Get all virtues
    virtues = db.query(VirtueModel).all()
    
    # Convert models to schemas
    return [convert_virtue_model_to_schema(virtue) for virtue in virtues]

@router.get("/{virtue_id}")
def get_virtue(virtue_id: str, db: Session = Depends(get_db)):
    # Get virtue by ID
    virtue = db.query(VirtueModel).filter(VirtueModel.id == virtue_id).first()
    if not virtue:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Virtue not found"
        )
    
    # Convert model to schema
    virtue_data = convert_virtue_model_to_schema(virtue)
    
    # Return as JSON without validation through Pydantic
    return virtue_data

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_virtue(virtue: Dict[str, Any], db: Session = Depends(get_db)):
    # Check if virtue with name exists
    db_virtue = db.query(VirtueModel).filter(VirtueModel.name == virtue["name"]).first()
    if db_virtue:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Virtue with this name already exists"
        )
    
    # Create new virtue
    related_virtues_json = json.dumps(virtue.get("related_virtues", [])) if virtue.get("related_virtues") else None
    literary_references_json = json.dumps(virtue.get("literary_references", [])) if virtue.get("literary_references") else None
    
    db_virtue = VirtueModel(
        name=virtue["name"],
        description=virtue["description"],
        deficiency=virtue["deficiency"],
        excess=virtue["excess"],
        category=virtue["category"],
        related_virtues=related_virtues_json,
        literary_references=literary_references_json
    )
    
    db.add(db_virtue)
    db.commit()
    db.refresh(db_virtue)
    
    # Convert and return
    return convert_virtue_model_to_schema(db_virtue)

@router.post("/chat")
async def chat_with_virtue(
    chat_data: Dict[str, Any] = Body(...),
    db: Session = Depends(get_db)
):
    """
    Endpoint for chatting about a specific virtue through a literary lens.
    Uses LLM to generate responses based on dynamic prompts.
    """
    virtue_id = chat_data.get("virtue_id")
    message = chat_data.get("message")
    literary_source = chat_data.get("literary_source")
    
    # Validate input
    if not virtue_id or not message:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Missing required fields"
        )
    
    # Get the virtue
    virtue = db.query(VirtueModel).filter(VirtueModel.id == virtue_id).first()
    if not virtue:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Virtue not found"
        )
    
    # Get literary references
    literary_references = []
    if virtue.literary_references:
        try:
            if isinstance(virtue.literary_references, str):
                literary_references = json.loads(virtue.literary_references)
            else:
                literary_references = virtue.literary_references
        except:
            literary_references = []
    
    # Find the specific literary source
    selected_source = None
    for ref in literary_references:
        if ref.get('work') == literary_source:
            selected_source = ref
            break
    
    # Generate prompt for LLM
    prompt = prompt_service.generate_virtue_chat_prompt(virtue, message, selected_source)
    
    # Get response from LLM
    response = await llm_service.get_response(prompt)
    
    return {"response": response}
# Update the suggested-questions endpoint in the virtues.py file

@router.post("/suggested-questions")
async def get_suggested_questions(
    request_data: Dict[str, Any] = Body(...),
    db: Session = Depends(get_db)
):
    """
    Endpoint for generating suggested questions about a virtue through a literary lens.
    Uses LLM to generate questions dynamically.
    
    Now supports conversation context for more relevant follow-up questions.
    """
    virtue_id = request_data.get("virtue_id")
    literary_source = request_data.get("literary_source")
    context_messages = request_data.get("context", [])  # Optional conversation context
    
    # Validate input
    if not virtue_id or not literary_source:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Missing required fields"
        )
    
    # Get the virtue
    virtue = db.query(VirtueModel).filter(VirtueModel.id == virtue_id).first()
    if not virtue:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Virtue not found"
        )
    
    # Get literary references
    literary_references = []
    if virtue.literary_references:
        try:
            if isinstance(virtue.literary_references, str):
                literary_references = json.loads(virtue.literary_references)
            else:
                literary_references = virtue.literary_references
        except:
            literary_references = []
    
    # Find the specific literary source
    selected_source = None
    for ref in literary_references:
        if ref.get('work') == literary_source:
            selected_source = ref
            break
    
    if not selected_source:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Literary source not found for this virtue"
        )
    
    # Generate prompt for LLM, including conversation context if available
    prompt = prompt_service.generate_suggested_questions_prompt(
        virtue, 
        selected_source,
        context_messages
    )
    
    # Get response from LLM
    response = await llm_service.get_response(prompt)
    
    # Parse the response as JSON
    try:
        questions = json.loads(response)
        # Ensure we have a list of strings
        if isinstance(questions, list) and all(isinstance(q, str) for q in questions):
            return {"questions": questions}
        else:
            # Fallback if response format is incorrect
            return {"questions": [
                f"What does {virtue.name} mean in the context of {selected_source['work']}?",
                f"How is {virtue.name} exemplified by characters in this work?",
                f"What lessons about {virtue.name} can we learn from this story?"
            ]}
    except:
        # Fallback if JSON parsing fails
        return {"questions": [
            f"What does {virtue.name} mean in the context of {selected_source['work']}?",
            f"How is {virtue.name} exemplified by characters in this work?",
            f"What lessons about {virtue.name} can we learn from this story?"
        ]}