from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
import os
import shutil
from fastapi import UploadFile, HTTPException
from app.models.document import Document
from app.schemas.document import DocumentCreate, DocumentUpdate
from app.core.config import settings

class DocumentService:
    def __init__(self, db: Session):
        self.db = db
        # Ensure upload directory exists
        os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    
    def get_documents(
        self, 
        skip: int = 0, 
        limit: int = 100, 
        employee_id: Optional[int] = None,
        document_type: Optional[str] = None
    ) -> List[Document]:
        """Get documents with optional filtering"""
        query = self.db.query(Document)
        
        if employee_id:
            query = query.filter(Document.employee_id == employee_id)
        
        if document_type:
            query = query.filter(Document.document_type == document_type)
        
        return query.order_by(Document.uploaded_at.desc()).offset(skip).limit(limit).all()
    
    def get_document(self, document_id: int) -> Optional[Document]:
        """Get a specific document by ID"""
        return self.db.query(Document).filter(Document.id == document_id).first()
    
    def upload_document(
        self, 
        employee_id: int, 
        document_type: str, 
        description: Optional[str], 
        file: UploadFile
    ) -> Document:
        """Upload a new document"""
        # Validate file size
        if file.size and file.size > settings.MAX_FILE_SIZE:
            raise HTTPException(status_code=400, detail="File size too large")
        
        # Generate unique filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_extension = os.path.splitext(file.filename)[1] if file.filename else ""
        filename = f"doc_{employee_id}_{timestamp}{file_extension}"
        
        # Save file to disk
        file_path = os.path.join(settings.UPLOAD_DIR, filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Create document record
        db_document = Document(
            employee_id=employee_id,
            document_type=document_type,
            file_name=file.filename or filename,
            file_path=file_path,
            file_size=file.size or 0,
            mime_type=file.content_type,
            description=description
        )
        
        self.db.add(db_document)
        self.db.commit()
        self.db.refresh(db_document)
        return db_document
    
    def update_document(self, document_id: int, document_update: DocumentUpdate) -> Optional[Document]:
        """Update an existing document"""
        db_document = self.get_document(document_id)
        if not db_document:
            return None
        
        update_data = document_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_document, field, value)
        
        self.db.commit()
        self.db.refresh(db_document)
        return db_document
    
    def delete_document(self, document_id: int) -> bool:
        """Delete a document"""
        db_document = self.get_document(document_id)
        if not db_document:
            return False
        
        # Delete file from disk
        try:
            if os.path.exists(db_document.file_path):
                os.remove(db_document.file_path)
        except OSError:
            pass  # File might already be deleted
        
        # Delete database record
        self.db.delete(db_document)
        self.db.commit()
        return True
    
    def get_employee_documents(self, employee_id: int):
        """Get all documents for a specific employee"""
        return self.db.query(Document)\
            .filter(Document.employee_id == employee_id)\
            .order_by(Document.uploaded_at.desc())\
            .all()
    
    def download_document(self, document_id: int):
        """Get document file for download"""
        document = self.get_document(document_id)
        if not document:
            raise HTTPException(status_code=404, detail="Document not found")
        
        if not os.path.exists(document.file_path):
            raise HTTPException(status_code=404, detail="Document file not found")
        
        return {
            "file_path": document.file_path,
            "file_name": document.file_name,
            "mime_type": document.mime_type
        }
    
    def get_document_statistics(self):
        """Get document statistics"""
        total_documents = self.db.query(Document).count()
        total_size = self.db.query(Document.file_size).scalar() or 0
        
        return {
            "total_documents": total_documents,
            "total_size_bytes": total_size,
            "total_size_mb": round(total_size / (1024 * 1024), 2)
        }
