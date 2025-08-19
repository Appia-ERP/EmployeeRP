from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_async_db
from app.schemas.performance import PerformanceReview, PerformanceReviewCreate, PerformanceReviewUpdate
from app.services.performance_service import PerformanceService

router = APIRouter()

@router.get("/", response_model=List[PerformanceReview])
async def get_performance_reviews(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    employee_id: Optional[int] = None,
    review_type: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_async_db)
):
    """Get performance reviews with optional filtering"""
    service = PerformanceService(db)
    return service.get_performance_reviews(skip=skip, limit=limit, employee_id=employee_id, review_type=review_type, status=status)

@router.get("/{review_id}", response_model=PerformanceReview)
async def get_performance_review(review_id: int, db: Session = Depends(get_async_db)):
    """Get a specific performance review by ID"""
    service = PerformanceService(db)
    review = service.get_performance_review(review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Performance review not found")
    return review

@router.post("/", response_model=PerformanceReview, status_code=status.HTTP_201_CREATED)
async def create_performance_review(review: PerformanceReviewCreate, db: Session = Depends(get_async_db)):
    """Create a new performance review"""
    service = PerformanceService(db)
    return service.create_performance_review(review)

@router.put("/{review_id}", response_model=PerformanceReview)
async def update_performance_review(
    review_id: int, 
    review_update: PerformanceReviewUpdate, 
    db: Session = Depends(get_async_db)
):
    """Update an existing performance review"""
    service = PerformanceService(db)
    updated_review = service.update_performance_review(review_id, review_update)
    if not updated_review:
        raise HTTPException(status_code=404, detail="Performance review not found")
    return updated_review

@router.delete("/{review_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_performance_review(review_id: int, db: Session = Depends(get_async_db)):
    """Delete a performance review"""
    service = PerformanceService(db)
    success = service.delete_performance_review(review_id)
    if not success:
        raise HTTPException(status_code=404, detail="Performance review not found")

@router.post("/{review_id}/submit")
async def submit_review(review_id: int, db: Session = Depends(get_async_db)):
    """Submit a performance review"""
    service = PerformanceService(db)
    return service.submit_review(review_id)

@router.post("/{review_id}/complete")
async def complete_review(review_id: int, db: Session = Depends(get_async_db)):
    """Mark a performance review as completed"""
    service = PerformanceService(db)
    return service.complete_review(review_id)

@router.get("/employee/{employee_id}/history")
async def get_employee_review_history(employee_id: int, db: Session = Depends(get_async_db)):
    """Get performance review history for a specific employee"""
    service = PerformanceService(db)
    return service.get_employee_review_history(employee_id)
