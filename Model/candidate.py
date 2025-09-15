from pydantic import BaseModel

class Candidate(BaseModel):
    candidate_id: int
    name: str
    party: str
    votes: int = 0
