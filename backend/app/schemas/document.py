from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DocumentBase(BaseModel):
    employee_id: int
    document_type: str
    file_name: str
    file_path: str
    file_size: Optional[int] = None
    mime_type: Optional[str] = None
    description: Optional[str] = None

class DocumentCreate(DocumentBase):
    company_id: int

class DocumentUpdate(BaseModel):
    document_type: Optional[str] = None
    description: Optional[str] = None

class DocumentInDB(DocumentBase):
    id: int
    company_id: int
    uploaded_at: datetime

    class Config:
        from_attributes = True

class Document(DocumentInDB):
    class Config:
        from_attributes = True
