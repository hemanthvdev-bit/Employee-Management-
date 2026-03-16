from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, employees, departments, leaves, announcements
from app.database import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Employee Management System",
    description="Full Stack HR & Employee Management — FastAPI + React + JWT",
    version="1.0.0",
    docs_url="/api/docs",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router,          prefix="/api/auth",          tags=["Auth"])
app.include_router(employees.router,     prefix="/api/employees",     tags=["Employees"])
app.include_router(departments.router,   prefix="/api/departments",   tags=["Departments"])
app.include_router(leaves.router,        prefix="/api/leaves",        tags=["Leave Requests"])
app.include_router(announcements.router, prefix="/api/announcements", tags=["Announcements"])

@app.get("/")
def root():
    return {"message": "Employee Management API running 👥", "docs": "/api/docs"}
