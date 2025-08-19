from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_async_db
from app.schemas.user import User, UserCreate, UserUpdate
from app.services.manager_service import ManagerService

router = APIRouter()

@router.get("/", response_model=List[User])
async def get_managers(
    company_id: int = Query(..., description="Company ID"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    department_id: Optional[int] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_async_db)
):
    """Get all managers with optional filtering"""
    service = ManagerService(db)
    return service.get_managers(company_id=company_id, skip=skip, limit=limit, department_id=department_id, status=status)

@router.get("/{manager_id}", response_model=User)
async def get_manager(
    manager_id: int, 
    company_id: int = Query(..., description="Company ID"),
    db: Session = Depends(get_async_db)
):
    """Get a specific manager by ID"""
    service = ManagerService(db)
    manager = service.get_manager(manager_id, company_id)
    if not manager:
        raise HTTPException(status_code=404, detail="Manager not found")
    return manager

@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
async def create_manager(manager: UserCreate, db: Session = Depends(get_async_db)):
    """Create a new manager"""
    service = ManagerService(db)
    return service.create_manager(manager)

@router.put("/{manager_id}", response_model=User)
async def update_manager(
    manager_id: int, 
    manager_update: UserUpdate,
    company_id: int = Query(..., description="Company ID"),
    db: Session = Depends(get_async_db)
):
    """Update an existing manager"""
    service = ManagerService(db)
    updated_manager = service.update_manager(manager_id, manager_update, company_id)
    if not updated_manager:
        raise HTTPException(status_code=404, detail="Manager not found")
    return updated_manager

@router.delete("/{manager_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_manager(
    manager_id: int, 
    company_id: int = Query(..., description="Company ID"),
    db: Session = Depends(get_async_db)
):
    """Delete a manager"""
    service = ManagerService(db)
    success = service.delete_manager(manager_id, company_id)
    if not success:
        raise HTTPException(status_code=404, detail="Manager not found")

@router.get("/{manager_id}/team")
async def get_manager_team(
    manager_id: int, 
    company_id: int = Query(..., description="Company ID"),
    db: Session = Depends(get_async_db)
):
    """Get all employees under a specific manager"""
    service = ManagerService(db)
    return service.get_manager_team(manager_id, company_id)
