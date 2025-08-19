from fastapi import APIRouter, Depends, HTTPException, status, Query, UploadFile, File
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_async_db
from app.schemas.document import Document, DocumentCreate, DocumentUpdate
from app.services.document_service import DocumentService

router = APIRouter()

@router.get("/", response_model=List[Document])
async def get_documents(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    employee_id: Optional[int] = None,
    document_type: Optional[str] = None,
    db: Session = Depends(get_async_db)
):
    """Get all documents with optional filtering"""
    service = DocumentService(db)
    return service.get_documents(skip=skip, limit=limit, employee_id=employee_id, document_type=document_type)

@router.get("/{document_id}", response_model=Document)
async def get_document(document_id: int, db: Session = Depends(get_async_db)):
    """Get a specific document by ID"""
    service = DocumentService(db)
    document = service.get_document(document_id)
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    return document

@router.post("/upload", response_model=Document, status_code=status.HTTP_201_CREATED)
async def upload_document(
    employee_id: int,
    document_type: str,
    description: Optional[str] = None,
    file: UploadFile = File(...),
    db: Session = Depends(get_async_db)
):
    """Upload a new document"""
    service = DocumentService(db)
    return service.upload_document(employee_id, document_type, description, file)

@router.put("/{document_id}", response_model=Document)
async def update_document(
    document_id: int, 
    document_update: DocumentUpdate, 
    db: Session = Depends(get_async_db)
):
    """Update an existing document"""
    service = DocumentService(db)
    updated_document = service.update_document(document_id, document_update)
    if not updated_document:
        raise HTTPException(status_code=404, detail="Document not found")
    return updated_document

@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_document(document_id: int, db: Session = Depends(get_async_db)):
    """Delete a document"""
    service = DocumentService(db)
    success = service.delete_document(document_id)
    if not success:
        raise HTTPException(status_code=404, detail="Document not found")

@router.get("/employee/{employee_id}/documents")
async def get_employee_documents(employee_id: int, db: Session = Depends(get_async_db)):
    """Get all documents for a specific employee"""
    service = DocumentService(db)
    return service.get_employee_documents(employee_id)

@router.get("/{document_id}/download")
async def download_document(document_id: int, db: Session = Depends(get_async_db)):
    """Download a document file"""
    service = DocumentService(db)
    return service.download_document(document_id)
