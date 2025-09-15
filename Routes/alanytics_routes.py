from fastapi import APIRouter
from Controller.analytics_controller import dp_histogram
from pydantic import BaseModel
from typing import Dict

router = APIRouter()

class DPQueryRequest(BaseModel):
    election_id: str
    query: Dict
    epsilon: float
    delta: float

@router.post("/analytics/dp")
def analytics_dp(request: DPQueryRequest):
    return dp_histogram(
        election_id=request.election_id,
        query=request.query,
        epsilon=request.epsilon,
        delta=request.delta
    )
