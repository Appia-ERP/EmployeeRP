from sqlalchemy import Column, Integer, String, Date, DateTime, ForeignKey, Time, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base

class Attendance(Base):
    __tablename__ = "attendances"
    
    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    date = Column(Date, nullable=False)
    check_in_time = Column(Time)
    check_out_time = Column(Time)
    location = Column(String)  # Office, Remote, etc.
    status = Column(String, default="Present")  # Present, Absent, Late, On Leave
    notes = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    company = relationship("Company", back_populates="attendances")
    user = relationship("User", back_populates="attendances")
    
    class Meta:
        unique_together = ('user_id', 'date')
