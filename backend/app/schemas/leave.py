from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime

class LeaveRequestBase(BaseModel):
    employee_id: int
    leave_type: str
    start_date: date
    end_date: date
    reason: Optional[str] = None
    status: str = "Pending"

class LeaveRequestCreate(LeaveRequestBase):
    company_id: int

class LeaveRequestUpdate(BaseModel):
    leave_type: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    reason: Optional[str] = None
    status: Optional[str] = None

class LeaveRequestInDB(LeaveRequestBase):
    id: int
    company_id: int
    days_requested: int
    approved_by: Optional[int] = None
    approved_at: Optional[datetime] = None
    comments: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class LeaveRequest(LeaveRequestInDB):
    class Config:
        from_attributes = True
