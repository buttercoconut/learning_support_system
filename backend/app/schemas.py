"""
Pydantic schemas for Student and Course.
"""
from pydantic import BaseModel, Field
from typing import List, Optional

class StudentBase(BaseModel):
    name: str = Field(..., example="홍길동")
    grade: int = Field(..., example=7)
    learning_level: str = Field(..., example="intermediate")

class StudentCreate(StudentBase):
    pass

class Student(StudentBase):
    id: int
    class Config:
        orm_mode = True

class CourseBase(BaseModel):
    title: str = Field(..., example="수학 1")
    description: Optional[str] = None

class CourseCreate(CourseBase):
    pass

class Course(CourseBase):
    id: int
    class Config:
        orm_mode = True
