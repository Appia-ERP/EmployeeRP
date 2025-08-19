from sqlalchemy.orm import Session
from sqlalchemy import and_
from typing import List, Optional
from datetime import datetime, date
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
import uuid

class UserService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_users(
        self, 
        company_id: int,
        skip: int = 0, 
        limit: int = 100, 
        department_id: Optional[int] = None,
        role: Optional[str] = None,
        employee_type: Optional[str] = None,
        status: Optional[str] = None
    ) -> List[User]:
        """Get users with optional filtering, scoped to a company"""
        query = self.db.query(User).filter(User.company_id == company_id)
        
        if department_id:
            query = query.filter(User.department_id == department_id)
        
        if role:
            query = query.filter(User.role == role)
            
        if employee_type:
            query = query.filter(User.employee_type == employee_type)
        
        if status:
            query = query.filter(User.status == status)
        
        return query.offset(skip).limit(limit).all()
    
    def get_users_by_role(
        self, 
        company_id: int,
        role: str,
        skip: int = 0, 
        limit: int = 100, 
        department_id: Optional[int] = None,
        status: Optional[str] = None
    ) -> List[User]:
        """Get users by role with optional filtering"""
        return self.get_users(
            company_id=company_id,
            skip=skip,
            limit=limit,
            department_id=department_id,
            role=role,
            status=status
        )
    
    def get_managers(
        self, 
        company_id: int,
        skip: int = 0, 
        limit: int = 100, 
        department_id: Optional[int] = None,
        status: Optional[str] = None
    ) -> List[User]:
        """Get managers (users with manager role) with optional filtering"""
        return self.get_users(
            company_id=company_id,
            skip=skip,
            limit=limit,
            department_id=department_id,
            role="manager",
            status=status
        )
    
    def get_user(self, user_id: int, company_id: Optional[int] = None) -> Optional[User]:
        """Get a specific user by ID, optionally scoped to a company"""
        query = self.db.query(User).filter(User.id == user_id)
        if company_id:
            query = query.filter(User.company_id == company_id)
        return query.first()
    
    def get_manager(self, manager_id: int, company_id: Optional[int] = None) -> Optional[User]:
        """Get a specific manager by ID - alias for get_user for backward compatibility"""
        user = self.get_user(manager_id, company_id)
        if user and user.role in ["manager", "admin", "owner"]:
            return user
        return None
    
    def create_user(self, user: UserCreate) -> User:
        """Create a new user"""
        # Generate unique employee ID if not provided
        if not user.employee_id:
            employee_id = f"EMP{datetime.now().year}-{str(uuid.uuid4())[:4].upper()}"
        else:
            employee_id = user.employee_id
        
        # Convert Pydantic model to dict and remove company_id from the data
        user_data = user.dict()
        
        db_user = User(
            employee_id=employee_id,
            **user_data
        )
        
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user
    
    def create_manager(self, manager: UserCreate) -> User:
        """Create a new manager - alias for create_user"""
        # Ensure role is set to manager
        manager.role = "manager"
        # Generate manager-specific employee ID
        if not manager.employee_id:
            manager.employee_id = f"MGR{datetime.now().year}-{str(uuid.uuid4())[:4].upper()}"
        return self.create_user(manager)
    
    def update_user(self, user_id: int, user_update: UserUpdate, company_id: Optional[int] = None) -> Optional[User]:
        """Update an existing user"""
        db_user = self.get_user(user_id, company_id)
        if not db_user:
            return None
        
        update_data = user_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_user, field, value)
        
        self.db.commit()
        self.db.refresh(db_user)
        return db_user
    
    def update_manager(self, manager_id: int, manager_update: UserUpdate, company_id: Optional[int] = None) -> Optional[User]:
        """Update an existing manager - alias for update_user"""
        return self.update_user(manager_id, manager_update, company_id)
    
    def delete_user(self, user_id: int, company_id: Optional[int] = None) -> bool:
        """Delete a user"""
        db_user = self.get_user(user_id, company_id)
        if not db_user:
            return False
        
        self.db.delete(db_user)
        self.db.commit()
        return True
    
    def delete_manager(self, manager_id: int, company_id: Optional[int] = None) -> bool:
        """Delete a manager - alias for delete_user"""
        return self.delete_user(manager_id, company_id)
    
    def get_user_attendance(
        self, 
        user_id: int, 
        company_id: int,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None
    ):
        """Get attendance records for a specific user"""
        from app.models.attendance import Attendance
        
        query = self.db.query(Attendance).filter(
            and_(
                Attendance.user_id == user_id,
                Attendance.company_id == company_id
            )
        )
        
        if start_date:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            query = query.filter(Attendance.date >= start)
        
        if end_date:
            end = datetime.strptime(end_date, "%Y-%m-%d").date()
            query = query.filter(Attendance.date <= end)
        
        return query.order_by(Attendance.date.desc()).all()
    
    def get_user_performance(self, user_id: int, company_id: int):
        """Get performance reviews for a specific user"""
        from app.models.performance import PerformanceReview
        
        return self.db.query(PerformanceReview)\
            .filter(
                and_(
                    PerformanceReview.user_id == user_id,
                    PerformanceReview.company_id == company_id
                )
            )\
            .order_by(PerformanceReview.review_date.desc())\
            .all()
    
    def get_manager_team(self, manager_id: int, company_id: int):
        """Get all users under a specific manager"""
        return self.db.query(User)\
            .filter(
                and_(
                    User.manager_id == manager_id,
                    User.company_id == company_id
                )
            )\
            .all()
    
    def get_company_owners(self, company_id: int) -> List[User]:
        """Get all company owners"""
        return self.db.query(User)\
            .filter(
                and_(
                    User.company_id == company_id,
                    User.role == "owner"
                )
            )\
            .all()
