# State Digital Health Mission - Factsheet Performance Dashboard

An enterprise full-stack web application designed to aggregate, analyze, and rank healthcare facilities based on critical performance indicators. The dashboard implements custom weighting configurations and facility exclusion rule engines to produce live leaderboards for healthcare monitoring.

## System Architecture

The application is split into a decoupled repository structure separating data persistence, analytical business logic, and user presentation layout.

* **Backend**: Python FastAPI with SQLAlchemy ORM handling automated database schema construction, exclusion filter calculations, and data processing.
* **Frontend**: React + TypeScript powered by Vite, implementing strict interface typing and an interactive, data-driven grid presentation.
* **Database**: PostgreSQL relational storage tracking metrics aggregated by year, month, and facility.




Backend Installation and Execution
Navigate to the backend directory:


cd backend
Build and activate a standalone Python virtual environment:


python -m venv venv
# Windows PowerShell execution:
.\venv\Scripts\Activate.ps1
# macOS/Linux execution:
source venv/bin/activate
Install required package dependencies:


pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic
Verify or change your target database connection string in main.py:

Python
DATABASE_URL = "postgresql://username:password@localhost:5432/ehealth_demo"
Launch the development server utilizing Uvicorn:


uvicorn main:app --reload
The interactive API catalog documentation will become accessible at http://127.0.0.1:8000/docs.

Frontend Installation and Execution
Open a new terminal instance and navigate to the frontend folder:


cd frontend
Install package requirements via npm:


npm install
Launch the local Vite web development asset server:


npm run dev
Open your browser and navigate to the local client dashboard instance at http://localhost:5173.

Click on the "Seed Mock Data" button located in the application header tool zone to populate tables and review performance structures in real-time.

API Specification Contracts
GET /api/v1/dashboard/kpis
Returns sorted, ranked performance matrices according to targeted parameters.

Query Parameters:

year (int, default: 2026)

month (int, default: 5)

Response Payload Structure:

JSON
[
  {
    "institution_name": "General Hospital TVM",
    "institution_type": "GH",
    "uhid_percentage": 75.0,
    "consultation_percentage": 91.67,
    "pharmacy_percentage": 90.91,
    "final_score": 59.85,
    "rank": 1
  }
]
POST /api/v1/seed
Seeds empty database instances with sandbox records to enable validation testing.

Interface and Styling Architecture
The user interface leverages Utility-First CSS components configured to deliver clear visual signals across complex structures:

Asynchronous UX Loading Toggles: Transparent UI switching states handle processing intervals cleanly.

Contextual Exception Reporting: Structured alert modules gracefully notify operators of connectivity drops.

Dynamic Style Highlights: Conditional layout evaluations isolate top performers via distinctive color markers.