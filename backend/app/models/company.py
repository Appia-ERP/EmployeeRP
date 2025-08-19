from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base

class Company(Base):
    __tablename__ = "companies"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    slug = Column(String, unique=True, index=True, nullable=False)  # URL-friendly identifier
    description = Column(Text)
    industry = Column(String)
    website = Column(String)
    phone = Column(String)
    email = Column(String)
    address = Column(Text)
    logo_url = Column(String)
    settings = Column(JSON)  # Company-specific settings
    subscription_plan = Column(String, default="basic")  # basic, premium, enterprise
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    users = relationship("User", back_populates="company")
    departments = relationship("Department", back_populates="company")
    attendances = relationship("Attendance", back_populates="company")
    leave_requests = relationship("LeaveRequest", back_populates="company")
    performance_reviews = relationship("PerformanceReview", back_populates="company")
    documents = relationship("Document", back_populates="company")
    rewards = relationship("Reward", back_populates="company")
    
    def __repr__(self):
        return f"<Company(id={self.id}, name='{self.name}', slug='{self.slug}')>"
