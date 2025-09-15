from fastapi import APIRouter
from Controller.homomorphic_controller import compute_homomorphic_result
from Model.homomorphic_model import HomomorphicResultResponse

router = APIRouter()

@router.post("/results/homomorphic", response_model=HomomorphicResultResponse)
def homomorphic_result(election_id: str):
    return compute_homomorphic_result(election_id)
