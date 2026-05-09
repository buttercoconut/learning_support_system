"""
FastAPI router for student endpoints.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import Student, StudentCreate
from ..services.student_service import StudentService

router = APIRouter()

@router.get("/", response_model=list[Student])
async def read_students(db: Session = Depends(get_db)):
    service = StudentService(db)
    return service.list_students()

@router.post("/", response_model=Student, status_code=status.HTTP_201_CREATED)
async def create_student(student_in: StudentCreate, db: Session = Depends(get_db)):
    service = StudentService(db)
    return service.create_student(student_in)

@router.get("/{student_id}", response_model=Student)
async def read_student(student_id: int, db: Session = Depends(get_db)):
    service = StudentService(db)
    student = service.get_student(student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.get("/{student_id}/recommend", response_model=list[Student])
async def recommend_material(student_id: int, db: Session = Depends(get_db)):
    service = StudentService(db)
    return service.recommend_material(student_id)
