# FleetTrack

A production-quality Fleet Management System built with FastAPI (Clean Architecture) and React.

## Overview
FleetTrack lets Fleet Managers and Admins manage fleets, vehicles, drivers, and trips, with role-based access control, automatic status transitions, and reporting/dashboard APIs.

## Features
- JWT authentication, bcrypt password hashing, role-based authorization (Admin, Fleet Manager)
- Full CRUD for Fleets, Vehicles, Drivers, Trips
- Business rules: one ongoing trip per driver/vehicle, vehicle must belong to trip's fleet, automatic vehicle/driver status sync on trip start/end
- Dashboard stats API, grouped reports (by vehicle/driver, fleet summary), search endpoints
- Swagger docs at `/docs`
- 22 passing pytest tests
- Seed data: 2 fleets, 10 vehicles, 8 drivers, 15 trips

## Architecture
Clean Architecture, single monolith (no microservices):
```
api/          -> thin routes (request/response only)
services/     -> business logic
repositories/ -> database access only
models/       -> SQLAlchemy ORM models
schemas/      -> Pydantic request/response models
core/         -> config, security, exceptions
```

## Folder Structure
```
fleettrack/
├── backend/
│   ├── app/
│   │   ├── api/v1/        (auth, fleets, vehicles, drivers, trips, dashboard, reports, search)
│   │   ├── core/          (config, security, exceptions)
│   │   ├── database/      (session, base)
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── repositories/
│   │   ├── services/
│   │   ├── utils/seed.py
│   │   ├── tests/
│   │   └── main.py
│   ├── alembic/
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── pages/ (Login, Dashboard, Fleets, Vehicles, Drivers, Trips)
│   │   ├── components/ (Layout, DataTable, Modal)
│   │   ├── context/AuthContext.jsx
│   │   └── api/client.js
│   └── Dockerfile
└── docker-compose.yml
```

## Installation

### Prerequisites
- Python 3.12, Node 20, PostgreSQL 16 (or Docker)

### Backend (local)
```bash
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # edit DATABASE_URL if not using Docker's Postgres
alembic upgrade head
python -m app.utils.seed
uvicorn app.main:app --reload
```

### Frontend (local)
```bash
cd frontend
npm install
npm run dev
```

## Running with Docker
```bash
docker compose up --build
```
This starts Postgres, runs migrations + seed data, and starts the backend (`:8000`) and frontend (`:3000`).

## API Documentation
Swagger UI: `http://localhost:8000/docs`
All responses follow `{ success, message, data }`.

## Environment Variables (backend/.env)
| Variable | Description | Default |
|---|---|---|
| DATABASE_URL | Postgres connection string | `postgresql://fleettrack:fleettrack@db:5432/fleettrack` |
| SECRET_KEY | JWT signing secret | change in production |
| ALGORITHM | JWT algorithm | HS256 |
| ACCESS_TOKEN_EXPIRE_MINUTES | Token lifetime | 60 |

## Seed Data / Demo Login
- Admin: `admin@fleettrack.com` / `Admin@123`
- Fleet Manager: `manager@fleettrack.com` / `Manager@123`

## Tests
```bash
cd backend
pytest app/tests/ -v
```
22/22 tests passing (auth, fleets, vehicles, drivers, trips + business rules).
