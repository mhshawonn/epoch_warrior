from fastapi import APIRouter, HTTPException, Query
from Controller.candidate_controller import create_candidate, get_all_candidates, get_candidate_by_id, get_candidate_votes,get_candidates_by_party
from Model.candidate import Candidate
from typing import List

router = APIRouter()

@router.post("/candidates", response_model=Candidate)
def add_candidate(candidate: Candidate):
    return create_candidate(candidate)



@router.get("/candidates/{candidate_id}", response_model=Candidate)
def candidate_by_id(candidate_id: int):
    return get_candidate_by_id(candidate_id)


@router.get("/candidates/{candidate_id}/votes")
def fetch_candidate_votes(candidate_id: int):
    return get_candidate_votes(candidate_id)

@router.get("/candidates")
def fetch_candidates_by_party(
    party: str = Query(..., description="Filter candidates by party name")
):
    return get_candidates_by_party(party)