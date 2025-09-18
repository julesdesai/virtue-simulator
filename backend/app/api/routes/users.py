from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.models.virtue.virtue import Virtue
from app.api.schemas.schemas import User, UserCreate, UserUpdate
from app.models.user.user import User as UserModel
from app.database import get_db

router = APIRouter()

@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    # Check if user with email exists
    db_user = db.query(UserModel).filter(UserModel.email == user.email).first()
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new user (password hashing would be implemented in a service)
    db_user = UserModel(
        email=user.email,
        username=user.username,
        hashed_password="hashed_" + user.password  # This is a placeholder, use proper hashing
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@router.get("/me", response_model=User)
def get_current_user(db: Session = Depends(get_db)):
    # This would use token authentication in a real implementation
    # For now, just return the first user as a placeholder
    db_user = db.query(UserModel).first()
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return db_user

@router.get("/virtues")
def get_user_virtues(db: Session = Depends(get_db)):
    # This would get the current user's selected virtues
    
    # For development, let's return all virtues
    virtues = db.query(Virtue).all()
    
    # This is a simplification - normally you'd only return user's selected virtues
    return virtues

@router.post("/virtues")
def select_virtues(virtue_ids: List[str], db: Session = Depends(get_db)):
    # This would update the current user's selected virtues
    # Placeholder implementation
    user = db.query(UserModel).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Store virtue_ids as JSON string
    import json
    user.selected_virtues = json.dumps(virtue_ids)
    db.commit()
    db.refresh(user)
    
    return {"status": "success", "message": "Virtues updated successfully"}