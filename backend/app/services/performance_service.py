from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from app.models.performance import PerformanceReview
from app.schemas.performance import PerformanceReviewCreate, PerformanceReviewUpdate

class PerformanceService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_performance_reviews(
        self, 
        skip: int = 0, 
        limit: int = 100, 
        employee_id: Optional[int] = None,
        review_type: Optional[str] = None,
        status: Optional[str] = None
    ) -> List[PerformanceReview]:
        """Get performance reviews with optional filtering"""
        query = self.db.query(PerformanceReview)
        
        if employee_id:
            query = query.filter(PerformanceReview.employee_id == employee_id)
        
        if review_type:
            query = query.filter(PerformanceReview.review_type == review_type)
        
        if status:
            query = query.filter(PerformanceReview.status == status)
        
        return query.order_by(PerformanceReview.review_date.desc()).offset(skip).limit(limit).all()
    
    def get_performance_review(self, review_id: int) -> Optional[PerformanceReview]:
        """Get a specific performance review by ID"""
        return self.db.query(PerformanceReview).filter(PerformanceReview.id == review_id).first()
    
    def create_performance_review(self, review: PerformanceReviewCreate) -> PerformanceReview:
        """Create a new performance review"""
        db_review = PerformanceReview(**review.dict())
        
        self.db.add(db_review)
        self.db.commit()
        self.db.refresh(db_review)
        return db_review
    
    def update_performance_review(self, review_id: int, review_update: PerformanceReviewUpdate) -> Optional[PerformanceReview]:
        """Update an existing performance review"""
        db_review = self.get_performance_review(review_id)
        if not db_review:
            return None
        
        update_data = review_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_review, field, value)
        
        self.db.commit()
        self.db.refresh(db_review)
        return db_review
    
    def delete_performance_review(self, review_id: int) -> bool:
        """Delete a performance review"""
        db_review = self.get_performance_review(review_id)
        if not db_review:
            return False
        
        self.db.delete(db_review)
        self.db.commit()
        return True
    
    def submit_review(self, review_id: int):
        """Submit a performance review"""
        db_review = self.get_performance_review(review_id)
        if not db_review:
            return None
        
        db_review.status = "Submitted"
        self.db.commit()
        return db_review
    
    def complete_review(self, review_id: int):
        """Mark a performance review as completed"""
        db_review = self.get_performance_review(review_id)
        if not db_review:
            return None
        
        db_review.status = "Completed"
        self.db.commit()
        return db_review
    
    def get_employee_review_history(self, employee_id: int):
        """Get performance review history for a specific employee"""
        return self.db.query(PerformanceReview)\
            .filter(PerformanceReview.employee_id == employee_id)\
            .order_by(PerformanceReview.review_date.desc())\
            .all()
    
    def get_average_rating(self, employee_id: int) -> float:
        """Get average performance rating for an employee"""
        reviews = self.db.query(PerformanceReview)\
            .filter(PerformanceReview.employee_id == employee_id, PerformanceReview.status == "Completed")\
            .all()
        
        if not reviews:
            return 0.0
        
        total_rating = sum(review.overall_rating for review in reviews)
        return round(total_rating / len(reviews), 2)
