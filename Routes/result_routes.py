from fastapi import APIRouter
from Controller.result_controller import get_voting_results
from Controller.result_controller import get_winners

router = APIRouter()

@router.get("/results")
def voting_results():
    return get_voting_results()


@router.get("/results/winner")
def winner_candidates():
    return get_winners()