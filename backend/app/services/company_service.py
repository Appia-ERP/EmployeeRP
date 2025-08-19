from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.company import Company
from app.models.user import User
from app.models.department import Department
from app.schemas.company import CompanyCreate, CompanyUpdate

class CompanyService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_companies(
        self, 
        skip: int = 0, 
        limit: int = 100, 
        is_active: Optional[bool] = None
    ) -> List[Company]:
        """Get companies with optional filtering"""
        query = self.db.query(Company)
        
        if is_active is not None:
            query = query.filter(Company.is_active == is_active)
        
        return query.offset(skip).limit(limit).all()
    
    def get_company(self, company_id: int) -> Optional[Company]:
        """Get a specific company by ID"""
        return self.db.query(Company).filter(Company.id == company_id).first()
    
    def get_company_by_slug(self, slug: str) -> Optional[Company]:
        """Get a company by its slug"""
        return self.db.query(Company).filter(Company.slug == slug).first()
    
    def create_company(self, company: CompanyCreate) -> Company:
        """Create a new company"""
        db_company = Company(**company.dict())
        
        self.db.add(db_company)
        self.db.commit()
        self.db.refresh(db_company)
        return db_company
    
    def update_company(self, company_id: int, company_update: CompanyUpdate) -> Optional[Company]:
        """Update an existing company"""
        db_company = self.get_company(company_id)
        if not db_company:
            return None
        
        update_data = company_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_company, field, value)
        
        self.db.commit()
        self.db.refresh(db_company)
        return db_company
    
    def delete_company(self, company_id: int) -> bool:
        """Delete a company"""
        db_company = self.get_company(company_id)
        if not db_company:
            return False
        
        self.db.delete(db_company)
        self.db.commit()
        return True
    
    def get_company_users(
        self, 
        company_id: int, 
        skip: int = 0, 
        limit: int = 100,
        role: Optional[str] = None
    ) -> List[User]:
        """Get all users in a company"""
        query = self.db.query(User).filter(User.company_id == company_id)
        
        if role:
            query = query.filter(User.role == role)
        
        return query.offset(skip).limit(limit).all()
    
    def get_company_departments(
        self, 
        company_id: int, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[Department]:
        """Get all departments in a company"""
        return self.db.query(Department)\
            .filter(Department.company_id == company_id)\
            .offset(skip)\
            .limit(limit)\
            .all()
    
    def get_company_stats(self, company_id: int) -> dict:
        """Get company statistics"""
        total_users = self.db.query(User).filter(User.company_id == company_id).count()
        total_employees = self.db.query(User).filter(
            User.company_id == company_id,
            User.role == "employee"
        ).count()
        total_managers = self.db.query(User).filter(
            User.company_id == company_id,
            User.role == "manager"
        ).count()
        total_departments = self.db.query(Department).filter(
            Department.company_id == company_id
        ).count()
        
        return {
            "total_users": total_users,
            "total_employees": total_employees,
            "total_managers": total_managers,
            "total_departments": total_departments
        }
