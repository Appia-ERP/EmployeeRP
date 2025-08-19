from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import date, datetime

class PerformanceReviewBase(BaseModel):
    employee_id: int
    reviewer_id: int
    review_type: str
    review_date: date
    overall_rating: float
    skills_rating: Optional[Dict[str, Any]] = None
    strengths: Optional[str] = None
    areas_for_improvement: Optional[str] = None
    goals: Optional[str] = None
    comments: Optional[str] = None
    status: str = "Draft"

class PerformanceReviewCreate(PerformanceReviewBase):
    company_id: int

class PerformanceReviewUpdate(BaseModel):
    review_type: Optional[str] = None
    review_date: Optional[date] = None
    overall_rating: Optional[float] = None
    skills_rating: Optional[Dict[str, Any]] = None
    strengths: Optional[str] = None
    areas_for_improvement: Optional[str] = None
    goals: Optional[str] = None
    comments: Optional[str] = None
    status: Optional[str] = None

class PerformanceReviewInDB(PerformanceReviewBase):
    id: int
    company_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class PerformanceReview(PerformanceReviewInDB):
    class Config:
        from_attributes = True
