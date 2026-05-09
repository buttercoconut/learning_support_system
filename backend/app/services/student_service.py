"""
Service layer for Student operations.
"""
from sqlalchemy.orm import Session
from typing import List

from . import models, schemas

class StudentService:
    def __init__(self, db: Session):
        self.db = db

    def get_student(self, student_id: int):
        return self.db.query(models.Student).filter(models.Student.id == student_id).first()

    def create_student(self, student_in: schemas.StudentCreate):
        db_student = models.Student(**student_in.dict())
        self.db.add(db_student)
        self.db.commit()
        self.db.refresh(db_student)
        return db_student

    def list_students(self) -> List[models.Student]:
        return self.db.query(models.Student).all()

    def recommend_material(self, student_id: int) -> List[schemas.Course]:
        # Simple logic: return courses not yet enrolled
        student = self.get_student(student_id)
        if not student:
            return []
        enrolled_ids = {c.id for c in student.courses}
        return self.db.query(models.Course).filter(~models.Course.id.in_(enrolled_ids)).all()
