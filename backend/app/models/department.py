from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base

class Department(Base):
    __tablename__ = "departments"
    
    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    name = Column(String, nullable=False)
    description = Column(Text)
    head_id = Column(Integer, ForeignKey("users.id"))  # Department head
    budget = Column(Float)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    company = relationship("Company", back_populates="departments")
    head = relationship("User", foreign_keys=[head_id])
    users = relationship("User", foreign_keys="User.department_id", back_populates="department")
    
    def __repr__(self):
        return f"<Department(id={self.id}, name='{self.name}', company_id={self.company_id})>"
