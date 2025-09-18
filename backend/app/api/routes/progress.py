from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
import random
from datetime import datetime
from app.models.virtue.virtue import Virtue
from app.api.schemas.schemas import Progress, ProgressCreate, ProgressUpdate
from app.models.progress.progress import Progress as ProgressModel, Insight as InsightModel
from app.database import get_db

router = APIRouter()

@router.get("/", response_model=List[dict])
def get_user_progress(db: Session = Depends(get_db)):
    # Create some mock progress data for now
    # In a real app, this would be fetched from the database
    virtues = db.query(Virtue).all()
    
    progress_list = []
    for virtue in virtues:
        progress = {
            "id": f"progress-{virtue.id}",
            "user_id": "mock-user-id",
            "virtue_id": virtue.id,
            "engagement_level": random.randint(0, 5),  # Random number for demonstration
            "average_alignment": round(random.uniform(0, 5), 1),  # Random float
            "current_level": random.randint(1, 3),
            "insights_count": random.randint(0, 3),
            "last_activity": datetime.now().isoformat(),
        }
        progress_list.append(progress)
    
    return progress_list

@router.get("/virtue/{virtue_id}", response_model=Progress)
def get_virtue_progress(virtue_id: str, db: Session = Depends(get_db)):
    # This would get progress for a specific virtue for the current user
    # Placeholder implementation - use a placeholder user ID
    user_id = "placeholder_user_id"
    
    progress = db.query(ProgressModel).filter(
        ProgressModel.user_id == user_id,
        ProgressModel.virtue_id == virtue_id
    ).first()
    
    if not progress:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Progress not found for this virtue"
        )
    
    return progress

@router.post("/", response_model=Progress, status_code=status.HTTP_201_CREATED)
def create_progress(progress: ProgressCreate, db: Session = Depends(get_db)):
    # Check if progress entry already exists for this user and virtue
    existing_progress = db.query(ProgressModel).filter(
        ProgressModel.user_id == progress.user_id,
        ProgressModel.virtue_id == progress.virtue_id
    ).first()
    
    if existing_progress:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Progress entry already exists for this user and virtue"
        )
    
    # Create new progress entry
    db_progress = ProgressModel(
        user_id=progress.user_id,
        virtue_id=progress.virtue_id,
        engagement_level=progress.engagement_level,
        average_alignment=progress.average_alignment,
        current_level=progress.current_level,
        insights_count=progress.insights_count,
        notes=progress.notes,
        last_activity=datetime.utcnow()
    )
    
    db.add(db_progress)
    db.commit()
    db.refresh(db_progress)
    
    return db_progress

@router.put("/{progress_id}", response_model=Progress)
def update_progress(
    progress_id: str, 
    progress_update: ProgressUpdate, 
    db: Session = Depends(get_db)
):
    # Get progress by ID
    db_progress = db.query(ProgressModel).filter(ProgressModel.id == progress_id).first()
    if not db_progress:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Progress not found"
        )
    
    # Update progress fields if provided
    if progress_update.engagement_level is not None:
        db_progress.engagement_level = progress_update.engagement_level
    
    if progress_update.average_alignment is not None:
        db_progress.average_alignment = progress_update.average_alignment
    
    if progress_update.current_level is not None:
        db_progress.current_level = progress_update.current_level
    
    if progress_update.insights_count is not None:
        db_progress.insights_count = progress_update.insights_count
    
    if progress_update.notes is not None:
        db_progress.notes = progress_update.notes
    
    # Update last activity timestamp
    db_progress.last_activity = datetime.utcnow()
    
    db.commit()
    db.refresh(db_progress)
    
    return db_progress

@router.get("/insights")
def get_user_insights(db: Session = Depends(get_db)):
    # This would get insights for the current user
    # Placeholder implementation - use a placeholder user ID
    user_id = "placeholder_user_id"
    
    # Get progress IDs for this user
    progress_ids = [p.id for p in db.query(ProgressModel).filter(ProgressModel.user_id == user_id).all()]
    
    # Get insights for these progress entries
    insights = db.query(InsightModel).filter(InsightModel.progress_id.in_(progress_ids)).all()
    
    return insights