# StaffHub — Employee Management System

A full-stack HR & Employee Management System built with **FastAPI + React + SQLAlchemy + JWT Auth + Docker**.

Showcases skills from Hemanth's resume: FastAPI, SQLAlchemy ORM, JWT/OAuth2, PyTest, ReactJS, Docker, Role-based access.

---

## Project Structure

```
employee-mgmt/
├── backend/
│   ├── app/
│   │   ├── api/              # employees, departments, leaves, announcements, auth
│   │   ├── models/           # SQLAlchemy models
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── services/         # JWT auth service
│   │   ├── config.py
│   │   ├── database.py
│   │   └── main.py
│   ├── tests/                # 8 PyTest tests
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── api/              # empApi.js
│   │   ├── pages/            # Login, Register, Dashboard
│   │   └── App.jsx
│   ├── index.html
│   └── package.json
├── docker-compose.yml
└── .gitignore
```

---

## Features

- **Auth** — JWT register/login (OAuth2)
- **Employees** — List, update, delete, filter by department
- **Departments** — Create & manage departments
- **Leave Requests** — Submit, approve/reject, view all
- **Announcements** — Post & delete company-wide announcements
- **Stats** — Total employees, active count, avg salary, pending leaves
- **Role System** — admin / manager / employee roles
- **8 PyTest tests** with TestClient
- **Docker** ready

---

## API Endpoints

| Method | Endpoint                      | Auth | Description           |
|--------|-------------------------------|------|-----------------------|
| POST   | /api/auth/register            | No   | Register employee     |
| POST   | /api/auth/login               | No   | Login → JWT token     |
| GET    | /api/employees/me             | Yes  | Get current user      |
| GET    | /api/employees/               | Yes  | List all employees    |
| PUT    | /api/employees/{id}           | Yes  | Update employee       |
| DELETE | /api/employees/{id}           | Yes  | Delete employee       |
| GET    | /api/employees/stats/summary  | Yes  | Employee stats        |
| GET    | /api/departments/             | Yes  | List departments      |
| POST   | /api/departments/             | Yes  | Create department     |
| DELETE | /api/departments/{id}         | Yes  | Delete department     |
| GET    | /api/leaves/                  | Yes  | My leave requests     |
| GET    | /api/leaves/all               | Yes  | All leave requests    |
| POST   | /api/leaves/                  | Yes  | Submit leave request  |
| PUT    | /api/leaves/{id}              | Yes  | Approve/reject leave  |
| DELETE | /api/leaves/{id}              | Yes  | Delete leave request  |
| GET    | /api/announcements/           | Yes  | List announcements    |
| POST   | /api/announcements/           | Yes  | Post announcement     |
| DELETE | /api/announcements/{id}       | Yes  | Delete announcement   |

---

## Run Locally

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```
API Docs: http://localhost:8000/api/docs

### Frontend
```bash
cd frontend
npm install
npm run dev
```
App: http://localhost:3000

---

## Run with Docker
```bash
docker-compose up --build
```

---

## Run Tests
```bash
cd backend
pytest tests/ -v
```

---

## Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit: StaffHub Employee Management FastAPI + React"
git remote add origin https://YOUR_TOKEN@github.com/hemanthvdev-bit/employee-mgmt.git
git branch -M main
git push -u origin main
```
