# Controller: audit_controller.py
from typing import List, Dict
from pydantic import BaseModel
from fastapi import HTTPException
import uuid

# Request Model
class ReportedTally(BaseModel):
    candidate_id: int
    votes: int

class Stratification(BaseModel):
    counties: List[str]

class AuditPlanRequest(BaseModel):
    election_id: str
    reported_tallies: List[ReportedTally]
    risk_limit_alpha: float
    audit_type: str
    stratification: Stratification

# Response Model
class AuditPlanResponse(BaseModel):
    audit_id: str
    initial_sample_size: int
    sampling_plan: str
    test: str
    status: str

# Dummy database
audits_db: List[AuditPlanResponse] = []

def plan_audit(request: AuditPlanRequest) -> AuditPlanResponse:
    # Generate a dummy audit_id
    audit_id = f"rla_{uuid.uuid4().hex[:4]}"
    
    # Dummy initial sample size
    initial_sample_size = 1200
    
    # Dummy sampling plan
    sampling_plan = "base64(csv of county proportions and random seeds)"
    
    response = AuditPlanResponse(
        audit_id=audit_id,
        initial_sample_size=initial_sample_size,
        sampling_plan=sampling_plan,
        test="kaplan-markov",
        status="planned"
    )
    
    audits_db.append(response)
    return response
