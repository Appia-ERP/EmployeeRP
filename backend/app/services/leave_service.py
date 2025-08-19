from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime, date
from app.models.leave import LeaveRequest
from app.schemas.leave import LeaveRequestCreate, LeaveRequestUpdate

class LeaveService:
    def __init__(self, db: Session):
        self.db = db
    
    def get_leave_requests(
        self, 
        skip: int = 0, 
        limit: int = 100, 
        employee_id: Optional[int] = None,
        leave_type: Optional[str] = None,
        status: Optional[str] = None
    ) -> List[LeaveRequest]:
        """Get leave requests with optional filtering"""
        query = self.db.query(LeaveRequest)
        
        if employee_id:
            query = query.filter(LeaveRequest.employee_id == employee_id)
        
        if leave_type:
            query = query.filter(LeaveRequest.leave_type == leave_type)
        
        if status:
            query = query.filter(LeaveRequest.status == status)
        
        return query.order_by(LeaveRequest.created_at.desc()).offset(skip).limit(limit).all()
    
    def get_leave_request(self, leave_id: int) -> Optional[LeaveRequest]:
        """Get a specific leave request by ID"""
        return self.db.query(LeaveRequest).filter(LeaveRequest.id == leave_id).first()
    
    def create_leave_request(self, leave_request: LeaveRequestCreate) -> LeaveRequest:
        """Create a new leave request"""
        # Calculate days requested
        days_requested = (leave_request.end_date - leave_request.start_date).days + 1
        
        db_leave_request = LeaveRequest(
            **leave_request.dict(),
            days_requested=days_requested
        )
        
        self.db.add(db_leave_request)
        self.db.commit()
        self.db.refresh(db_leave_request)
        return db_leave_request
    
    def update_leave_request(self, leave_id: int, leave_update: LeaveRequestUpdate) -> Optional[LeaveRequest]:
        """Update an existing leave request"""
        db_leave_request = self.get_leave_request(leave_id)
        if not db_leave_request:
            return None
        
        update_data = leave_update.dict(exclude_unset=True)
        
        # Recalculate days if dates changed
        if 'start_date' in update_data or 'end_date' in update_data:
            start_date = update_data.get('start_date', db_leave_request.start_date)
            end_date = update_data.get('end_date', db_leave_request.end_date)
            update_data['days_requested'] = (end_date - start_date).days + 1
        
        for field, value in update_data.items():
            setattr(db_leave_request, field, value)
        
        self.db.commit()
        self.db.refresh(db_leave_request)
        return db_leave_request
    
    def delete_leave_request(self, leave_id: int) -> bool:
        """Delete a leave request"""
        db_leave_request = self.get_leave_request(leave_id)
        if not db_leave_request:
            return False
        
        self.db.delete(db_leave_request)
        self.db.commit()
        return True
    
    def approve_leave_request(self, leave_id: int, manager_id: int, comments: Optional[str] = None):
        """Approve a leave request"""
        db_leave_request = self.get_leave_request(leave_id)
        if not db_leave_request:
            return None
        
        db_leave_request.status = "Approved"
        db_leave_request.approved_by = manager_id
        db_leave_request.approved_at = datetime.now()
        db_leave_request.comments = comments
        
        self.db.commit()
        return db_leave_request
    
    def reject_leave_request(self, leave_id: int, manager_id: int, comments: Optional[str] = None):
        """Reject a leave request"""
        db_leave_request = self.get_leave_request(leave_id)
        if not db_leave_request:
            return None
        
        db_leave_request.status = "Rejected"
        db_leave_request.approved_by = manager_id
        db_leave_request.approved_at = datetime.now()
        db_leave_request.comments = comments
        
        self.db.commit()
        return db_leave_request
    
    def get_employee_leave_requests(self, employee_id: int):
        """Get all leave requests for a specific employee"""
        return self.db.query(LeaveRequest)\
            .filter(LeaveRequest.employee_id == employee_id)\
            .order_by(LeaveRequest.created_at.desc())\
            .all()
    
    def get_pending_approval_requests(self):
        """Get all leave requests pending approval"""
        return self.db.query(LeaveRequest)\
            .filter(LeaveRequest.status == "Pending")\
            .order_by(LeaveRequest.created_at.asc())\
            .all()
    
    def get_leave_statistics(self, employee_id: Optional[int] = None):
        """Get leave statistics"""
        query = self.db.query(LeaveRequest)
        
        if employee_id:
            query = query.filter(LeaveRequest.employee_id == employee_id)
        
        total_requests = query.count()
        approved_requests = query.filter(LeaveRequest.status == "Approved").count()
        rejected_requests = query.filter(LeaveRequest.status == "Rejected").count()
        pending_requests = query.filter(LeaveRequest.status == "Pending").count()
        
        total_days = query.filter(LeaveRequest.status == "Approved")\
            .with_entities(LeaveRequest.days_requested)\
            .scalar() or 0
        
        return {
            "total_requests": total_requests,
            "approved": approved_requests,
            "rejected": rejected_requests,
            "pending": pending_requests,
            "total_days": total_days
        }
