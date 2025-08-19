from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date, datetime

class UserBase(BaseModel):
    email: EmailStr
    username: str
    first_name: str
    last_name: str
    phone: Optional[str] = None
    address: Optional[str] = None
    profile_picture: Optional[str] = None
    employee_id: Optional[str] = None
    date_of_birth: Optional[date] = None
    date_of_joining: Optional[date] = None
    department_id: Optional[int] = None
    position: Optional[str] = None
    employee_type: Optional[str] = None
    salary: Optional[float] = None
    work_location: Optional[str] = None
    shift_schedule: Optional[str] = None
    manager_id: Optional[int] = None
    role: str = "employee"
    is_active: bool = True
    is_superuser: bool = False
    status: str = "Active"

class UserCreate(BaseModel):
    company_id: int
    email: EmailStr
    username: str
    password: str
    first_name: str
    last_name: str
    phone: Optional[str] = None
    address: Optional[str] = None
    profile_picture: Optional[str] = None
    employee_id: Optional[str] = None
    date_of_birth: Optional[date] = None
    date_of_joining: Optional[date] = None
    department_id: Optional[int] = None
    position: Optional[str] = None
    employee_type: Optional[str] = None
    salary: Optional[float] = None
    work_location: Optional[str] = None
    shift_schedule: Optional[str] = None
    manager_id: Optional[int] = None
    role: str = "employee"

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    username: Optional[str] = None
    password: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    profile_picture: Optional[str] = None
    employee_id: Optional[str] = None
    date_of_birth: Optional[date] = None
    date_of_joining: Optional[date] = None
    department_id: Optional[int] = None
    position: Optional[str] = None
    employee_type: Optional[str] = None
    salary: Optional[float] = None
    work_location: Optional[str] = None
    shift_schedule: Optional[str] = None
    manager_id: Optional[int] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None
    is_superuser: Optional[bool] = None
    status: Optional[str] = None

class UserInDB(UserBase):
    id: int
    company_id: int
    hashed_password: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class User(UserBase):
    id: int
    company_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    full_name: Optional[str] = None
    is_manager: Optional[bool] = None
    is_company_owner: Optional[bool] = None

    class Config:
        from_attributes = True
