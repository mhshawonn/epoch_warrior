from fastapi import HTTPException
from Model.voter_model import Voter
from Data.data import voters_db
from typing import List

def create_voter(voter: Voter) -> Voter:
    # Check unique voter_id
    for v in voters_db:
        if v.voter_id == voter.voter_id:
            raise HTTPException(status_code=400, detail=f"Voter with id: {voter.voter_id} already exists")
    
    voters_db.append(voter)
    return voter

def get_all_voters() -> List[Voter]:
    return voters_db

def get_voter_by_id(voter_id: int) -> Voter:
    for v in voters_db:
        if v.voter_id == voter_id:
            return v
    raise HTTPException(status_code=404, detail=f"Voter with id: {voter_id} not found")
