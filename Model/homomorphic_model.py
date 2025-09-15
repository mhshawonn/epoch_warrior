from pydantic import BaseModel
from typing import List

class TrusteeShare(BaseModel):
    trustee_id: str
    share: str
    proof: str

class CandidateTally(BaseModel):
    candidate_id: int
    votes: int

class HomomorphicResultRequest(BaseModel):
    election_id: str
    trustee_decrypt_shares: List[TrusteeShare]

class HomomorphicResultResponse(BaseModel):
    election_id: str
    encrypted_tally_root: str
    candidate_tallies: List[CandidateTally]
    decryption_proof: str
    transparency: dict
