"""
FastAPI application entry point for Learning Support System.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routes import student, course
from .database import engine, Base

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Learning Support System API")

# Allow CORS for frontend development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vue dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(student.router, prefix="/students", tags=["students"])
app.include_router(course.router, prefix="/courses", tags=["courses"])

@app.get("/")
async def root():
    return {"message": "Welcome to Learning Support System API"}
