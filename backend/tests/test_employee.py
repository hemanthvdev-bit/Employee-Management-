from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db

engine = create_engine("sqlite:///./test_employee.db", connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try: yield db
    finally: db.close()

app.dependency_overrides[get_db] = override_get_db
Base.metadata.create_all(bind=engine)
client = TestClient(app)

def get_token(username="emp1", email="emp1@test.com"):
    client.post("/api/auth/register", json={"username": username, "email": email, "full_name": "Test User", "password": "pass123"})
    r = client.post("/api/auth/login", data={"username": username, "password": "pass123"})
    return r.json()["access_token"]

def test_register():
    r = client.post("/api/auth/register", json={"username": "newuser", "email": "new@test.com", "full_name": "New User", "password": "pass123"})
    assert r.status_code == 201
    assert r.json()["full_name"] == "New User"

def test_login():
    client.post("/api/auth/register", json={"username": "loginuser", "email": "login@test.com", "full_name": "Login User", "password": "pass123"})
    r = client.post("/api/auth/login", data={"username": "loginuser", "password": "pass123"})
    assert r.status_code == 200
    assert "access_token" in r.json()

def test_get_me():
    token = get_token()
    r = client.get("/api/employees/me", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 200
    assert "username" in r.json()

def test_create_department():
    token = get_token()
    r = client.post("/api/departments/", json={"name": "Engineering", "description": "Software team"},
                    headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 201
    assert r.json()["name"] == "Engineering"

def test_get_employees():
    token = get_token()
    r = client.get("/api/employees/", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 200
    assert isinstance(r.json(), list)

def test_create_leave():
    token = get_token("leaveuser", "leave@test.com")
    r = client.post("/api/leaves/", json={"leave_type": "vacation", "start_date": "2026-07-01", "end_date": "2026-07-05", "reason": "Summer holiday"},
                    headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 201
    assert r.json()["leave_type"] == "vacation"

def test_create_announcement():
    token = get_token()
    r = client.post("/api/announcements/", json={"title": "Team Meeting", "content": "We have a team meeting on Friday."},
                    headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 201
    assert r.json()["title"] == "Team Meeting"

def test_employee_stats():
    token = get_token()
    r = client.get("/api/employees/stats/summary", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 200
    assert "total" in r.json()
