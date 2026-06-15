
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from uuid import uuid4

app = FastAPI(title="Bug Tracker API")

# Define the exact origin of your frontend application
origins = [
    "http://localhost:3000",
]

# Add the CORS middleware to your FastAPI app
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,             # Allows requests from your frontend port
    allow_credentials=True,
    allow_methods=["*"],               # Allows all HTTP methods (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],               # Allows all headers
)

# In-memory storage
BUGS = []

class Bug(BaseModel):
    id: str
    title: str
    description: str
    severity: str
    status: str

class BugCreate(BaseModel):
    title: str
    description: str
    severity: str

@app.get("/bugs")
def get_bugs(status: Optional[str] = None, severity: Optional[str] = None):
    results = BUGS
    if status:
        results = [b for b in results if b["status"].lower() == status.lower()]
    if severity:
        results = [b for b in results if b["severity"].lower() == severity.lower()]
    return results

@app.post("/bugs", status_code=201)
def create_bug(bug: BugCreate):
    new_bug = {
        "id": str(uuid4()),
        "title": bug.title,
        "description": bug.description,
        "severity": bug.severity,
        "status": "Open"
    }
    BUGS.append(new_bug)
    return new_bug

@app.patch("/bugs/{bug_id}")
def update_bug(bug_id: str, payload: dict):
    for b in BUGS:
        if b["id"] == bug_id:
            b.update(payload)
            return b
    raise HTTPException(status_code=404, detail="Bug not found")

@app.delete("/bugs/{bug_id}")
def delete_bug(bug_id: str):
    global BUGS
    BUGS = [b for b in BUGS if b["id"] != bug_id]
    return {"message": "deleted"}
