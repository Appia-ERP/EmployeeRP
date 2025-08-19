from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Date, Float, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    username = Column(String, index=True, nullable=False)  # Unique within company
    hashed_password = Column(String, nullable=False)
    
    # Personal Information
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    phone = Column(String)
    address = Column(Text)
    profile_picture = Column(String)
    
    # Employment Information
    employee_id = Column(String, index=True)  # Company-specific employee ID
    date_of_birth = Column(Date)
    date_of_joining = Column(Date)
    department_id = Column(Integer, ForeignKey("departments.id"))
    position = Column(String)
    employee_type = Column(String)  # manager, blue_collar, white_collar, executive, etc.
    salary = Column(Float)
    work_location = Column(String)
    shift_schedule = Column(String)
    manager_id = Column(Integer, ForeignKey("users.id"))
    
    # System Information
    role = Column(String, default="employee")  # owner, admin, manager, employee
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    status = Column(String, default="Active")  # Active, Inactive, On Leave, Terminated
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    company = relationship("Company", back_populates="users")
    department = relationship("Department", foreign_keys=[department_id], back_populates="users")
    manager = relationship("User", remote_side=[id], back_populates="direct_reports")
    direct_reports = relationship("User", back_populates="manager")
    
    # User-related relationships
    attendances = relationship("Attendance", back_populates="user")
    performance_reviews = relationship("PerformanceReview", foreign_keys="PerformanceReview.user_id", back_populates="user")
    conducted_reviews = relationship("PerformanceReview", foreign_keys="PerformanceReview.reviewer_id")
    documents = relationship("Document", back_populates="user")
    leave_requests = relationship("LeaveRequest", foreign_keys="LeaveRequest.user_id", back_populates="user")
    employee_rewards = relationship("EmployeeReward", back_populates="user")
    approved_leaves = relationship("LeaveRequest", foreign_keys="LeaveRequest.approved_by")
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    @property
    def is_manager(self):
        return self.role in ["manager", "admin", "owner"] or len(self.direct_reports) > 0
    
    @property
    def is_company_owner(self):
        return self.role == "owner"
    
    def __repr__(self):
        return f"<User(id={self.id}, email='{self.email}', role='{self.role}', company_id={self.company_id})>"
