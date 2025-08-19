from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_async_db
from app.schemas.leave import LeaveRequest, LeaveRequestCreate, LeaveRequestUpdate
from app.services.leave_service import LeaveService

router = APIRouter()

@router.get("/", response_model=List[LeaveRequest])
async def get_leave_requests(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    employee_id: Optional[int] = None,
    leave_type: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_async_db)
):
    """Get all leave requests with optional filtering"""
    service = LeaveService(db)
    return service.get_leave_requests(skip=skip, limit=limit, employee_id=employee_id, leave_type=leave_type, status=status)

@router.get("/{leave_id}", response_model=LeaveRequest)
async def get_leave_request(leave_id: int, db: Session = Depends(get_async_db)):
    """Get a specific leave request by ID"""
    service = LeaveService(db)
    leave_request = service.get_leave_request(leave_id)
    if not leave_request:
        raise HTTPException(status_code=404, detail="Leave request not found")
    return leave_request

@router.post("/", response_model=LeaveRequest, status_code=status.HTTP_201_CREATED)
async def create_leave_request(leave_request: LeaveRequestCreate, db: Session = Depends(get_async_db)):
    """Create a new leave request"""
    service = LeaveService(db)
    return service.create_leave_request(leave_request)

@router.put("/{leave_id}", response_model=LeaveRequest)
async def update_leave_request(
    leave_id: int, 
    leave_update: LeaveRequestUpdate, 
    db: Session = Depends(get_async_db)
):
    """Update an existing leave request"""
    service = LeaveService(db)
    updated_request = service.update_leave_request(leave_id, leave_update)
    if not updated_request:
        raise HTTPException(status_code=404, detail="Leave request not found")
    return updated_request

@router.delete("/{leave_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_leave_request(leave_id: int, db: Session = Depends(get_async_db)):
    """Delete a leave request"""
    service = LeaveService(db)
    success = service.delete_leave_request(leave_id)
    if not success:
        raise HTTPException(status_code=404, detail="Leave request not found")

@router.post("/{leave_id}/approve")
async def approve_leave_request(leave_id: int, manager_id: int, comments: Optional[str] = None, db: Session = Depends(get_async_db)):
    """Approve a leave request"""
    service = LeaveService(db)
    return service.approve_leave_request(leave_id, manager_id, comments)

@router.post("/{leave_id}/reject")
async def reject_leave_request(leave_id: int, manager_id: int, comments: Optional[str] = None, db: Session = Depends(get_async_db)):
    """Reject a leave request"""
    service = LeaveService(db)
    return service.reject_leave_request(leave_id, manager_id, comments)

@router.get("/employee/{employee_id}/requests")
async def get_employee_leave_requests(employee_id: int, db: Session = Depends(get_async_db)):
    """Get all leave requests for a specific employee"""
    service = LeaveService(db)
    return service.get_employee_leave_requests(employee_id)

@router.get("/pending-approval")
async def get_pending_approval_requests(db: Session = Depends(get_async_db)):
    """Get all leave requests pending approval"""
    service = LeaveService(db)
    return service.get_pending_approval_requests()
