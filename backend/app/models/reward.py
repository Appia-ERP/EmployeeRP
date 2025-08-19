from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Integer as SQLInteger
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base

class Reward(Base):
    __tablename__ = "rewards"
    
    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    name = Column(String, nullable=False)
    description = Column(Text)
    points_required = Column(SQLInteger, default=0)
    quantity_available = Column(SQLInteger, default=0)
    quantity_claimed = Column(SQLInteger, default=0)
    status = Column(String, default="Active")  # Active, Inactive, Low Stock
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    company = relationship("Company", back_populates="rewards")
    employee_rewards = relationship("EmployeeReward", back_populates="reward")
    
    @property
    def is_available(self):
        return self.status == "Active" and self.quantity_available > self.quantity_claimed

class EmployeeReward(Base):
    __tablename__ = "employee_rewards"
    
    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    reward_id = Column(Integer, ForeignKey("rewards.id"), nullable=False)
    reward_type = Column(String, nullable=False)  # Bonus, Recognition, Gift, etc.
    details = Column(Text)
    points_awarded = Column(SQLInteger, default=0)
    awarded_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    company = relationship("Company")
    user = relationship("User", back_populates="employee_rewards")
    reward = relationship("Reward", back_populates="employee_rewards")
