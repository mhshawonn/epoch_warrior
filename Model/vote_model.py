from pydantic import BaseModel
from datetime import datetime

class Vote(BaseModel):
    vote_id: int
    voter_id: int
    candidate_id: int
    timestamp: datetime  # keep it as datetime
