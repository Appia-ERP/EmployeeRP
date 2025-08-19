from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date, datetime, time
from app.models.attendance import Attendance
from app.schemas.attendance import AttendanceCreate, AttendanceUpdate

class AttendanceService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_attendance_records(
        self, 
        skip: int = 0, 
        limit: int = 100, 
        date: Optional[date] = None,
        employee_id: Optional[int] = None,
        status: Optional[str] = None
    ) -> List[Attendance]:
        """Get attendance records with optional filtering"""
        query = self.db.query(Attendance)
        
        if date:
            query = query.filter(Attendance.date == date)
        
        if employee_id:
            query = query.filter(Attendance.employee_id == employee_id)
        
        if status:
            query = query.filter(Attendance.status == status)
        
        return query.order_by(Attendance.date.desc()).offset(skip).limit(limit).all()
    
    def get_attendance_record(self, attendance_id: int) -> Optional[Attendance]:
        """Get a specific attendance record by ID"""
        return self.db.query(Attendance).filter(Attendance.id == attendance_id).first()
    
    def create_attendance_record(self, attendance: AttendanceCreate) -> Attendance:
        """Create a new attendance record"""
        db_attendance = Attendance(**attendance.dict())
        
        self.db.add(db_attendance)
        self.db.commit()
        self.db.refresh(db_attendance)
        return db_attendance
    
    def update_attendance_record(self, attendance_id: int, attendance_update: AttendanceUpdate) -> Optional[Attendance]:
        """Update an existing attendance record"""
        db_attendance = self.get_attendance_record(attendance_id)
        if not db_attendance:
            return None
        
        update_data = attendance_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_attendance, field, value)
        
        self.db.commit()
        self.db.refresh(db_attendance)
        return db_attendance
    
    def delete_attendance_record(self, attendance_id: int) -> bool:
        """Delete an attendance record"""
        db_attendance = self.get_attendance_record(attendance_id)
        if not db_attendance:
            return False
        
        self.db.delete(db_attendance)
        self.db.commit()
        return True
    
    def check_in_employee(self, employee_id: int):
        """Mark employee check-in for today"""
        today = date.today()
        current_time = datetime.now().time()
        
        # Check if attendance record already exists for today
        existing_record = self.db.query(Attendance)\
            .filter(Attendance.employee_id == employee_id, Attendance.date == today)\
            .first()
        
        if existing_record:
            # Update existing record
            existing_record.check_in_time = current_time
            existing_record.status = "Present"
            self.db.commit()
            return existing_record
        else:
            # Create new record
            new_record = Attendance(
                employee_id=employee_id,
                date=today,
                check_in_time=current_time,
                status="Present"
            )
            self.db.add(new_record)
            self.db.commit()
            self.db.refresh(new_record)
            return new_record
    
    def check_out_employee(self, employee_id: int):
        """Mark employee check-out for today"""
        today = date.today()
        current_time = datetime.now().time()
        
        # Find today's attendance record
        record = self.db.query(Attendance)\
            .filter(Attendance.employee_id == employee_id, Attendance.date == today)\
            .first()
        
        if record:
            record.check_out_time = current_time
            self.db.commit()
            return record
        else:
            # Create record if none exists
            new_record = Attendance(
                employee_id=employee_id,
                date=today,
                check_out_time=current_time,
                status="Present"
            )
            self.db.add(new_record)
            self.db.commit()
            self.db.refresh(new_record)
            return new_record
    
    def get_today_summary(self):
        """Get today's attendance summary"""
        today = date.today()
        
        total_employees = self.db.query(Attendance.employee_id)\
            .filter(Attendance.date == today)\
            .distinct()\
            .count()
        
        present_count = self.db.query(Attendance)\
            .filter(Attendance.date == today, Attendance.status == "Present")\
            .count()
        
        late_count = self.db.query(Attendance)\
            .filter(Attendance.date == today, Attendance.status == "Late")\
            .count()
        
        absent_count = self.db.query(Attendance)\
            .filter(Attendance.date == today, Attendance.status == "Absent")\
            .count()
        
        return {
            "date": today,
            "total_employees": total_employees,
            "present": present_count,
            "late": late_count,
            "absent": absent_count,
            "attendance_rate": round((present_count / total_employees * 100), 2) if total_employees > 0 else 0
        }
