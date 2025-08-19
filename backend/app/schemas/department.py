from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DepartmentBase(BaseModel):
    name: str
    description: Optional[str] = None
    budget: Optional[float] = None
    head_id: Optional[int] = None

class DepartmentCreate(DepartmentBase):
    company_id: int

class DepartmentUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    budget: Optional[float] = None
    head_id: Optional[int] = None
    is_active: Optional[bool] = None

class DepartmentInDB(DepartmentBase):
    id: int
    company_id: int
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class Department(DepartmentInDB):
    class Config:
        from_attributes = True
