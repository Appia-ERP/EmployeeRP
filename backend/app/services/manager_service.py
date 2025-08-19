from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
import uuid
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.services.user_service import UserService

class ManagerService:
    def __init__(self, db: Session):
        self.db = db
        self.user_service = UserService(db)
    
    def get_managers(
        self, 
        company_id: int,
        skip: int = 0, 
        limit: int = 100, 
        department_id: Optional[int] = None,
        status: Optional[str] = None
    ) -> List[User]:
        """Get managers with optional filtering"""
        return self.user_service.get_managers(
            company_id=company_id,
            skip=skip,
            limit=limit,
            department_id=department_id,
            status=status
        )
    
    def get_manager(self, manager_id: int, company_id: Optional[int] = None) -> Optional[User]:
        """Get a specific manager by ID"""
        return self.user_service.get_manager(manager_id, company_id)
    
    def create_manager(self, manager: UserCreate) -> User:
        """Create a new manager"""
        return self.user_service.create_manager(manager)
    
    def update_manager(self, manager_id: int, manager_update: UserUpdate, company_id: Optional[int] = None) -> Optional[User]:
        """Update an existing manager"""
        return self.user_service.update_manager(manager_id, manager_update, company_id)
    
    def delete_manager(self, manager_id: int, company_id: Optional[int] = None) -> bool:
        """Delete a manager"""
        return self.user_service.delete_manager(manager_id, company_id)
    
    def get_manager_team(self, manager_id: int, company_id: int):
        """Get all employees under a specific manager"""
        return self.user_service.get_manager_team(manager_id, company_id)
