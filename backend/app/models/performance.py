from sqlalchemy import Column, Integer, String, Date, DateTime, ForeignKey, Text, Float, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base

class PerformanceReview(Base):
    __tablename__ = "performance_reviews"
    
    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    reviewer_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    review_type = Column(String, nullable=False)  # Annual, Mid-Year, Quarterly, etc.
    review_date = Column(Date, nullable=False)
    overall_rating = Column(Float, nullable=False)  # 1.0 to 5.0
    skills_rating = Column(JSON)  # {"leadership": 4.5, "communication": 4.8, ...}
    strengths = Column(Text)
    areas_for_improvement = Column(Text)
    goals = Column(Text)
    comments = Column(Text)
    status = Column(String, default="Draft")  # Draft, Submitted, Reviewed, Completed
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    company = relationship("Company", back_populates="performance_reviews")
    user = relationship("User", foreign_keys=[user_id], back_populates="performance_reviews")
    reviewer = relationship("User", foreign_keys=[reviewer_id], back_populates="conducted_reviews")
