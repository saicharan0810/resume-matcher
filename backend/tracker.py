from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from datetime import date
try:
    from .database import SessionLocal, Application
except ImportError:
    from database import SessionLocal, Application

router = APIRouter(prefix="/applications", tags=["applications"])

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class ApplicationBase(BaseModel):
    role: str
    company: str
    status: str = "Applied"
    job_url: Optional[str] = None
    notes: Optional[str] = None
    date_applied: Optional[date] = None

class ApplicationCreate(ApplicationBase):
    pass

class ApplicationUpdate(ApplicationBase):
    pass

class ApplicationResponse(ApplicationBase):
    id: int

    class Config:
        from_attributes = True

@router.post("/", response_model=ApplicationResponse)
def create_application(application: ApplicationCreate, db: Session = Depends(get_db)):
    db_application = Application(**application.model_dump())
    if not db_application.date_applied:
        # Default to today if not provided (though model default handles this too, this is safe)
        from datetime import date
        db_application.date_applied = date.today()
        
    db.add(db_application)
    db.commit()
    db.refresh(db_application)
    return db_application

@router.get("/", response_model=List[ApplicationResponse])
def read_applications(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    applications = db.query(Application).offset(skip).limit(limit).all()
    return applications

@router.get("/{application_id}", response_model=ApplicationResponse)
def read_application(application_id: int, db: Session = Depends(get_db)):
    application = db.query(Application).filter(Application.id == application_id).first()
    if application is None:
        raise HTTPException(status_code=404, detail="Application not found")
    return application

@router.put("/{application_id}", response_model=ApplicationResponse)
def update_application(application_id: int, application: ApplicationUpdate, db: Session = Depends(get_db)):
    db_app = db.query(Application).filter(Application.id == application_id).first()
    if db_app is None:
        raise HTTPException(status_code=404, detail="Application not found")
    
    for key, value in application.model_dump(exclude_unset=True).items():
        setattr(db_app, key, value)
    
    db.commit()
    db.refresh(db_app)
    return db_app

@router.delete("/{application_id}")
def delete_application(application_id: int, db: Session = Depends(get_db)):
    db_app = db.query(Application).filter(Application.id == application_id).first()
    if db_app is None:
        raise HTTPException(status_code=404, detail="Application not found")
    
    db.delete(db_app)
    db.commit()
    return {"ok": True}
