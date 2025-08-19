from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
from app.core.database import get_async_db
from app.schemas.attendance import Attendance, AttendanceCreate, AttendanceUpdate
from app.services.attendance_service import AttendanceService

router = APIRouter()

@router.get("/", response_model=List[Attendance])
async def get_attendance_records(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    date: Optional[date] = None,
    employee_id: Optional[int] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_async_db)
):
    """Get attendance records with optional filtering"""
    service = AttendanceService(db)
    return service.get_attendance_records(skip=skip, limit=limit, date=date, employee_id=employee_id, status=status)

@router.get("/{attendance_id}", response_model=Attendance)
async def get_attendance_record(attendance_id: int, db: Session = Depends(get_async_db)):
    """Get a specific attendance record by ID"""
    service = AttendanceService(db)
    record = service.get_attendance_record(attendance_id)
    if not record:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    return record

@router.post("/", response_model=Attendance, status_code=status.HTTP_201_CREATED)
async def create_attendance_record(attendance: AttendanceCreate, db: Session = Depends(get_async_db)):
    """Create a new attendance record"""
    service = AttendanceService(db)
    return service.create_attendance_record(attendance)

@router.put("/{attendance_id}", response_model=Attendance)
async def update_attendance_record(
    attendance_id: int, 
    attendance_update: AttendanceUpdate, 
    db: Session = Depends(get_async_db)
):
    """Update an existing attendance record"""
    service = AttendanceService(db)
    updated_record = service.update_attendance_record(attendance_id, attendance_update)
    if not updated_record:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    return updated_record

@router.delete("/{attendance_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_attendance_record(attendance_id: int, db: Session = Depends(get_async_db)):
    """Delete an attendance record"""
    service = AttendanceService(db)
    success = service.delete_attendance_record(attendance_id)
    if not success:
        raise HTTPException(status_code=404, detail="Attendance record not found")

@router.post("/check-in")
async def check_in_employee(employee_id: int, db: Session = Depends(get_async_db)):
    """Mark employee check-in for today"""
    service = AttendanceService(db)
    return service.check_in_employee(employee_id)

@router.post("/check-out")
async def check_out_employee(employee_id: int, db: Session = Depends(get_async_db)):
    """Mark employee check-out for today"""
    service = AttendanceService(db)
    return service.check_out_employee(employee_id)

@router.get("/today/summary")
async def get_today_summary(db: Session = Depends(get_async_db)):
    """Get today's attendance summary"""
    service = AttendanceService(db)
    return service.get_today_summary()
