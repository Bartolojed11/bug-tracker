
# Bug Tracker (SDET CI/CD Practice Project)

## Features
- Create bug
- List bugs
- Delete bug
- Filter via API

## Tech Stack
- FastAPI (backend)
- Vanilla JS (frontend)
- pytest (unit tests)

---

## Setup

### 1. Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend runs at:
http://localhost:8000

---

### 2. Frontend
Open:
```
frontend/index.html
```

Make sure backend is running first.

---

### 3. Run Tests
```bash
cd backend
pytest
```

---

## Notes
- No database (in-memory only)
- No authentication
- Designed for CI/CD + SDET practice
