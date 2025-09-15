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


def update_voter(voter_id: int, voter_data: Voter) -> Voter:
    for i, v in enumerate(voters_db):
        if v.voter_id == voter_id:
            # age validation
            if voter_data.age < 18:
                raise HTTPException(status_code=400, detail=f"invalid age: {voter_data.age}, must be 18 or older")
            voters_db[i].name = voter_data.name
            voters_db[i].age = voter_data.age
            return voters_db[i]
    raise HTTPException(status_code=404, detail=f"voter with id: {voter_id} was not found")
