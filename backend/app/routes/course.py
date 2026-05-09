"""
FastAPI router for course endpoints.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import Course, CourseCreate
from ..services.course_service import CourseService

router = APIRouter()

@router.get("/", response_model=list[Course])
async def read_courses(db: Session = Depends(get_db)):
    service = CourseService(db)
    return service.list_courses()

@router.post("/", response_model=Course, status_code=status.HTTP_201_CREATED)
async def create_course(course_in: CourseCreate, db: Session = Depends(get_db)):
    service = CourseService(db)
    return service.create_course(course_in)

@router.get("/{course_id}", response_model=Course)
async def read_course(course_id: int, db: Session = Depends(get_db)):
    service = CourseService(db)
    course = service.get_course(course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course
