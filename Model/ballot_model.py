from pydantic import BaseModel
from datetime import datetime

class Ballot(BaseModel):
    ballot_id: str
    election_id: str
    status: str
    nullifier: str
    anchored_at: datetime




from typing import List


class RankedBallot(BaseModel):
    election_id: str
    voter_id: int
    ranking: List[int]  # Candidate IDs in preference order
    timestamp: datetime

class RankedBallotResponse(BaseModel):
    ballot_id: str
    status: str
