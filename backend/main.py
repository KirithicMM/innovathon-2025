from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware 
from fastapi.responses import JSONResponse
from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
import httpx
import json
from datetime import datetime
import os
from dotenv import load_dotenv
import sqlite3
from pathlib import Path

# Load environment variables
load_dotenv()

app = FastAPI(
    title="Innavathon 2025 API",
    description="Backend API for Innavathon 2025 Hackathon Registration",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Web3Forms Configuration
WEB3FORMS_ACCESS_KEY = os.getenv("WEB3FORMS_ACCESS_KEY", "YOUR_WEB3FORMS_ACCESS_KEY")
WEB3FORMS_API_URL = "https://api.web3forms.com/submit"

# Database Setup
DB_PATH = Path("innavathon.db")

def init_db():
    """Initialize SQLite database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            team_name TEXT NOT NULL,
            team_leader TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            phone TEXT NOT NULL,
            college TEXT NOT NULL,
            team_size INTEGER NOT NULL,
            track TEXT NOT NULL,
            project_idea TEXT,
            terms_accepted BOOLEAN NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'pending'
        )
    """)
    
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

# Pydantic Models
class RegistrationRequest(BaseModel):
    teamName: str = Field(..., min_length=2, max_length=100)
    teamLeader: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    phone: str = Field(..., pattern=r'^\d{10}$')
    college: str = Field(..., min_length=2, max_length=200)
    teamSize: int = Field(..., ge=1, le=4)
    track: str = Field(..., pattern=r'^(healthcare|robotics|agriculture|education)$')
    projectIdea: Optional[str] = Field(None, max_length=1000)
    terms: bool = Field(..., description="Must be true")
    
    @field_validator('terms')
    @classmethod
    def terms_must_be_accepted(cls, v):
        if not v:
            raise ValueError('Terms and conditions must be accepted')
        return v

class RegistrationResponse(BaseModel):
    success: bool
    message: str
    registration_id: Optional[int] = None

# Helper Functions
def save_to_database(data: dict) -> int:
    """Save registration data to SQLite database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            INSERT INTO registrations 
            (team_name, team_leader, email, phone, college, team_size, track, project_idea, terms_accepted)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data['teamName'],
            data['teamLeader'],
            data['email'],
            data['phone'],
            data['college'],
            data['teamSize'],
            data['track'],
            data.get('projectIdea', ''),
            data['terms']
        ))
        
        conn.commit()
        registration_id = cursor.lastrowid
        return registration_id
    
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    finally:
        conn.close()

async def send_to_web3forms(data: dict) -> bool:
    """Send registration data to Web3Forms for email notification"""
    
    # Map track codes to readable names
    track_names = {
        'healthcare': 'Health Care',
        'robotics': 'Robotics',
        'agriculture': 'Agriculture',
        'education': 'Smart Education'
    }
    
    # Prepare email content
    email_data = {
        "access_key": WEB3FORMS_ACCESS_KEY,
        "subject": f"New Registration: {data['teamName']} - Innavathon 2025",
        "from_name": "Innavathon 2025",
        "email": data['email'],
        "name": data['teamLeader'],
        "message": f"""
New Registration Details:

Team Name: {data['teamName']}
Team Leader: {data['teamLeader']}
Email: {data['email']}
Phone: {data['phone']}
College: {data['college']}
Team Size: {data['teamSize']} member(s)
Track: {track_names.get(data['track'], data['track'])}

Project Idea:
{data.get('projectIdea', 'Not provided')}

Registration Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        """.strip()
    }
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                WEB3FORMS_API_URL,
                json=email_data,
                timeout=10.0
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get('success', False)
            return False
    
    except Exception as e:
        print(f"Web3Forms error: {str(e)}")
        return False

async def send_confirmation_email(data: dict) -> bool:
    """Send confirmation email to participant"""
    
    track_names = {
        'healthcare': 'Health Care',
        'robotics': 'Robotics',
        'agriculture': 'Agriculture',
        'education': 'Smart Education'
    }
    
    confirmation_data = {
        "access_key": WEB3FORMS_ACCESS_KEY,
        "subject": "Registration Confirmed - Innavathon 2025",
        "from_name": "Innavathon 2025",
        "email": data['email'],
        "name": data['teamLeader'],
        "message": f"""
Dear {data['teamLeader']},

Thank you for registering for Innavathon 2025!

Your registration has been successfully received. Here are your registration details:

Team Name: {data['teamName']}
Team Leader: {data['teamLeader']}
Team Size: {data['teamSize']} member(s)
Track: {track_names.get(data['track'], data['track'])}
College: {data['college']}

What's Next?
1. You will receive further details about the hackathon via email
2. Keep checking our website for announcements
3. Prepare your team and start brainstorming ideas

Important Dates:
- Event Date: December 31, 2025
- Venue: To be announced

For any queries, contact us at:
Email: info@combosquare.in
Phone: +91 98765 43210

Best regards,
Team ComboSquare
Innavathon 2025
        """.strip()
    }
    
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                WEB3FORMS_API_URL,
                json=confirmation_data,
                timeout=10.0
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get('success', False)
            return False
    
    except Exception as e:
        print(f"Confirmation email error: {str(e)}")
        return False

# API Endpoints
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Innavathon 2025 API",
        "version": "1.0.0",
        "status": "active"
    }

@app.post("/api/register", response_model=RegistrationResponse)
async def register(registration: RegistrationRequest):
    """
    Register a team for Innavathon 2025
    
    - Validates registration data
    - Saves to database
    - Sends email notifications via Web3Forms
    """
    
    try:
        # Convert Pydantic model to dict
        data = registration.dict()
        
        # Save to database
        registration_id = save_to_database(data)
        
        # Send notification to organizers (non-blocking)
        await send_to_web3forms(data)
        
        # Send confirmation email to participant (non-blocking)
        await send_confirmation_email(data)
        
        return RegistrationResponse(
            success=True,
            message="Registration successful! Check your email for confirmation.",
            registration_id=registration_id
        )
    
    except HTTPException as he:
        raise he
    
    except Exception as e:
        print(f"Registration error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Registration failed. Please try again later."
        )

@app.get("/api/registrations/count")
async def get_registrations_count():
    """Get total number of registrations"""
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM registrations")
    count = cursor.fetchone()[0]
    
    conn.close()
    
    return {"total_registrations": count}

@app.get("/api/registrations/stats")
async def get_registration_stats():
    """Get registration statistics by track"""
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Total registrations
    cursor.execute("SELECT COUNT(*) FROM registrations")
    total = cursor.fetchone()[0]
    
    # Registrations by track
    cursor.execute("""
        SELECT track, COUNT(*) as count 
        FROM registrations 
        GROUP BY track
    """)
    
    tracks = {}
    for row in cursor.fetchall():
        tracks[row[0]] = row[1]
    
    # Team size distribution
    cursor.execute("""
        SELECT team_size, COUNT(*) as count 
        FROM registrations 
        GROUP BY team_size
    """)
    
    team_sizes = {}
    for row in cursor.fetchall():
        team_sizes[f"{row[0]}_member"] = row[1]
    
    conn.close()
    
    return {
        "total_registrations": total,
        "by_track": tracks,
        "by_team_size": team_sizes
    }

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }

# Error Handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"success": False, "message": exc.detail}
    )

@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"success": False, "message": "Internal server error"}
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)