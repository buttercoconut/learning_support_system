"""
Service layer for Course operations.
"""
from sqlalchemy.orm import Session
from typing import List

from . import models, schemas

class CourseService:
    def __init__(self, db: Session):
        self.db = db

    def get_course(self, course_id: int):
        return self.db.query(models.Course).filter(models.Course.id == course_id).first()

    def create_course(self, course_in: schemas.CourseCreate):
        db_course = models.Course(**course_in.dict())
        self.db.add(db_course)
        self.db.commit()
        self.db.refresh(db_course)
        return db_course

    def list_courses(self) -> List[models.Course]:
        return self.db.query(models.Course).all()
