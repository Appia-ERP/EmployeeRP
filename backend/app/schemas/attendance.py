from pydantic import BaseModel
from typing import Optional
from datetime import date, time, datetime

class AttendanceBase(BaseModel):
    employee_id: int
    date: date
    check_in_time: Optional[time] = None
    check_out_time: Optional[time] = None
    location: Optional[str] = None
    status: str = "Present"
    notes: Optional[str] = None

class AttendanceCreate(AttendanceBase):
    company_id: int

class AttendanceUpdate(BaseModel):
    check_in_time: Optional[time] = None
    check_out_time: Optional[time] = None
    location: Optional[str] = None
    status: Optional[str] = None
    notes: Optional[str] = None

class AttendanceInDB(AttendanceBase):
    id: int
    company_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class Attendance(AttendanceInDB):
    class Config:
        from_attributes = True
