from fastapi import APIRouter
from Controller.voter_controller import create_voter, get_all_voters, get_voter_by_id,update_voter, delete_voter
from Model.voter_model import Voter,VoterUpdate
from typing import List

router = APIRouter()

@router.post("/voters", response_model=Voter)
def add_voter(voter: Voter):
    return create_voter(voter)

@router.get("/voters", response_model=List[Voter])
def all_voters():
    return get_all_voters()

@router.get("/voters/{voter_id}", response_model=Voter)
def voter_by_id(voter_id: int):
    return get_voter_by_id(voter_id)


@router.put("/voters/{voter_id}", response_model=Voter)
def edit_voter(voter_id: int, voter: VoterUpdate):
    return update_voter(voter_id, voter)

@router.delete("/voters/{voter_id}")
def remove_voter(voter_id: int):
    return delete_voter(voter_id)
