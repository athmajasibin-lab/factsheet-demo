# backend/main.py
import os
from fastapi import FastAPI, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from typing import List, Optional

# 1. Database Configuration (Update user/password as per your local Postgres setup)
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:root@localhost:5432/ehealth_demo")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# 2. Database Models
class Institution(Base):
    __tablename__ = "institutions"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    type = Column(String, nullable=False) # 'FHC', 'CHC', 'GH', 'DH', 'TH'

class MonthlyMetric(Base):
    __tablename__ = "monthly_metrics"
    id = Column(Integer, primary_key=True, index=True)
    institution_id = Column(Integer, ForeignKey("institutions.id"), nullable=False)
    year = Column(Integer, nullable=False)
    month = Column(Integer, nullable=False)
    total_visits = Column(Integer, default=0)
    uhid_visits = Column(Integer, default=0)
    doctor_consultations = Column(Integer, default=0)
    pharmacy_prescriptions = Column(Integer, default=0)

# Create tables in the database
Base.metadata.create_all(bind=engine)

# 3. Pydantic Schemas (API Contracts)
class KpiResponse(BaseModel):
    institution_name: str
    institution_type: str
    uhid_percentage: float
    consultation_percentage: float
    pharmacy_percentage: float
    final_score: float
    rank: Optional[int] = None

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 4. FastAPI Setup
app = FastAPI(title="eHealth Factsheet Demo API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Seed Data Endpoint (Run this once to populate your DB)
@app.post("/api/v1/seed")
def seed_data(db: Session = Depends(get_db)):
    if db.query(Institution).count() == 0:
        inst1 = Institution(name="General Hospital TVM", type="GH")
        inst2 = Institution(name="FHC Peroorkada", type="FHC")
        inst3 = Institution(name="CHC Vizhinjam", type="CHC")
        db.add_all([inst1, inst2, inst3])
        db.commit()

        m1 = MonthlyMetric(institution_id=inst1.id, year=2026, month=5, total_visits=12000, uhid_visits=9000, doctor_consultations=11000, pharmacy_prescriptions=10000)
        m2 = MonthlyMetric(institution_id=inst2.id, year=2026, month=5, total_visits=4000, uhid_visits=3600, doctor_consultations=3800, pharmacy_prescriptions=3500)
        m3 = MonthlyMetric(institution_id=inst3.id, year=2026, month=5, total_visits=450, uhid_visits=200, doctor_consultations=0, pharmacy_prescriptions=0) # Reception Only Mock
        db.add_all([m1, m2, m3])
        db.commit()
        return {"status": "Database Seeded successfully with test data"}
    return {"status": "Database already contains records"}

# Main Aggregation and Score KPI Endpoint
@app.get("/api/v1/dashboard/kpis", response_model=List[KpiResponse])
def get_dashboard_kpis(year: int = 2026, month: int = 5, db: Session = Depends(get_db)):
    metrics = db.query(MonthlyMetric).join(Institution).filter(
        MonthlyMetric.year == year, MonthlyMetric.month == month
    ).all()
    
    results = []
    for m in metrics:
        inst = db.query(Institution).filter(Institution.id == m.institution_id).first()
        
        # Factsheet Exclusion Rule: Filter out lower activity/reception-only metrics
        if m.total_visits < 500 and m.doctor_consultations == 0:
            continue
            
        uhid_pct = (m.uhid_visits / m.total_visits * 100) if m.total_visits > 0 else 0
        consult_pct = (m.doctor_consultations / m.total_visits * 100) if m.total_visits > 0 else 0
        pharm_pct = (m.pharmacy_prescriptions / m.doctor_consultations * 100) if m.doctor_consultations > 0 else 0
        
        # Scoring Weights matching the factsheet constraints
        if inst.type in ['GH', 'DH', 'TH']:
            # Secondary formula configuration weight allocation
            final_score = (uhid_pct * 0.25) + (consult_pct * 0.25) + (pharm_pct * 0.20)
        else:
            # Primary facility layout weight allocation
            final_score = (uhid_pct * 0.25) + (consult_pct * 0.25) + (pharm_pct * 0.25)
            
        results.append({
            "institution_name": inst.name,
            "institution_type": inst.type,
            "uhid_percentage": round(uhid_pct, 2),
            "consultation_percentage": round(consult_pct, 2),
            "pharmacy_percentage": round(pharm_pct, 2),
            "final_score": round(final_score, 2)
        })
        
    # Dynamic Leaderboard sorting allocation
    results.sort(key=lambda x: x["final_score"], reverse=True)
    for index, record in enumerate(results):
        record["rank"] = index + 1
        
    return results