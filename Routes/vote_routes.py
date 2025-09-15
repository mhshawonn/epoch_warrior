from fastapi import APIRouter, Query
from Controller.vote_controller import cast_vote, get_vote_timeline,cast_weighted_vote,get_votes_in_range
from Model.vote_model import Vote
from pydantic import BaseModel

router = APIRouter()

class VoteRequest(BaseModel):
    voter_id: int
    candidate_id: int

@router.post("/votes", response_model=Vote)
def vote(request: VoteRequest):
    return cast_vote(request.voter_id, request.candidate_id)

@router.get("/votes/timeline")
def vote_timeline(candidate_id: int = Query(..., description="ID of the candidate")):
    return get_vote_timeline(candidate_id)


@router.post("/votes/weighted", response_model=Vote)
def weighted_vote(
    voter_id: int = Query(..., description="ID of the voter"),
    candidate_id: int = Query(..., description="ID of the candidate"),
    weight: int = Query(..., description="Weight of the vote")
):
    return cast_weighted_vote(voter_id, candidate_id, weight)

@router.get("/votes/range")
def votes_in_range(
    candidate_id: int = Query(...),
    from_: str = Query(..., alias="from"),
    to: str = Query(...)
):
    return get_votes_in_range(candidate_id, from_, to)