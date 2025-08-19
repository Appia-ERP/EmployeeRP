from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_async_db
from app.schemas.company import Company, CompanyCreate, CompanyUpdate
from app.services.company_service import CompanyService

router = APIRouter()

@router.get("/", response_model=List[Company])
async def get_companies(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    is_active: Optional[bool] = None,
    db: Session = Depends(get_async_db)
):
    """Get all companies with optional filtering"""
    service = CompanyService(db)
    return service.get_companies(skip=skip, limit=limit, is_active=is_active)

@router.get("/{company_id}", response_model=Company)
async def get_company(company_id: int, db: Session = Depends(get_async_db)):
    """Get a specific company by ID"""
    service = CompanyService(db)
    company = service.get_company(company_id)
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company

@router.post("/", response_model=Company, status_code=status.HTTP_201_CREATED)
async def create_company(company: CompanyCreate, db: Session = Depends(get_async_db)):
    """Create a new company"""
    service = CompanyService(db)
    return service.create_company(company)

@router.put("/{company_id}", response_model=Company)
async def update_company(
    company_id: int, 
    company_update: CompanyUpdate,
    db: Session = Depends(get_async_db)
):
    """Update an existing company"""
    service = CompanyService(db)
    updated_company = service.update_company(company_id, company_update)
    if not updated_company:
        raise HTTPException(status_code=404, detail="Company not found")
    return updated_company

@router.delete("/{company_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_company(company_id: int, db: Session = Depends(get_async_db)):
    """Delete a company"""
    service = CompanyService(db)
    success = service.delete_company(company_id)
    if not success:
        raise HTTPException(status_code=404, detail="Company not found")

@router.get("/{company_id}/users")
async def get_company_users(
    company_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    role: Optional[str] = None,
    db: Session = Depends(get_async_db)
):
    """Get all users in a company"""
    service = CompanyService(db)
    return service.get_company_users(company_id, skip, limit, role)

@router.get("/{company_id}/departments")
async def get_company_departments(
    company_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_async_db)
):
    """Get all departments in a company"""
    service = CompanyService(db)
    return service.get_company_departments(company_id, skip, limit)
