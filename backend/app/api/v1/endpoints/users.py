from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_async_db
from app.schemas.user import User, UserCreate, UserUpdate
from app.services.user_service import UserService

router = APIRouter()

@router.get("/", response_model=List[User])
async def get_users(
    company_id: int = Query(..., description="Company ID"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    department_id: Optional[int] = None,
    role: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_async_db)
):
    """Get all users with optional filtering"""
    service = UserService(db)
    return service.get_users(
        company_id=company_id, 
        skip=skip, 
        limit=limit, 
        department_id=department_id, 
        role=role, 
        status=status
    )

@router.get("/{user_id}", response_model=User)
async def get_user(
    user_id: int, 
    company_id: int = Query(..., description="Company ID"),
    db: Session = Depends(get_async_db)
):
    """Get a specific user by ID"""
    service = UserService(db)
    user = service.get_user(user_id, company_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate, db: Session = Depends(get_async_db)):
    """Create a new user"""
    service = UserService(db)
    return service.create_user(user)

@router.put("/{user_id}", response_model=User)
async def update_user(
    user_id: int, 
    user_update: UserUpdate,
    company_id: int = Query(..., description="Company ID"),
    db: Session = Depends(get_async_db)
):
    """Update an existing user"""
    service = UserService(db)
    updated_user = service.update_user(user_id, user_update, company_id)
    if not updated_user:
        raise HTTPException(status_code=404, detail="User not found")
    return updated_user

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: int, 
    company_id: int = Query(..., description="Company ID"),
    db: Session = Depends(get_async_db)
):
    """Delete a user"""
    service = UserService(db)
    success = service.delete_user(user_id, company_id)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")

@router.get("/{user_id}/attendance")
async def get_user_attendance(
    user_id: int, 
    company_id: int = Query(..., description="Company ID"),
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    db: Session = Depends(get_async_db)
):
    """Get attendance records for a specific user"""
    service = UserService(db)
    return service.get_user_attendance(user_id, company_id, start_date, end_date)

@router.get("/{user_id}/performance")
async def get_user_performance(
    user_id: int, 
    company_id: int = Query(..., description="Company ID"),
    db: Session = Depends(get_async_db)
):
    """Get performance reviews for a specific user"""
    service = UserService(db)
    return service.get_user_performance(user_id, company_id)
