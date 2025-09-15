from fastapi import APIRouter
from pydantic import BaseModel
from Controller.ballot_controller import submit_encrypted_ballot
from Model.ballot_model import Ballot

router = APIRouter()

class EncryptedBallotRequest(BaseModel):
    election_id: str
    ciphertext: str
    zk_proof: str
    voter_pubkey: str
    nullifier: str
    signature: str

@router.post("/ballots/encrypted", response_model=Ballot)
def encrypted_ballot(req: EncryptedBallotRequest):
    return submit_encrypted_ballot(
        election_id=req.election_id,
        ciphertext=req.ciphertext,
        zk_proof=req.zk_proof,
        voter_pubkey=req.voter_pubkey,
        nullifier=req.nullifier,
        signature=req.signature
    )


from Model.ballot_model import RankedBallot, RankedBallotResponse
from Controller.ballot_controller import submit_ranked_ballot



@router.post("/ballots/ranked", response_model=RankedBallotResponse)
def submit_ranked(ballot: RankedBallot):
    return submit_ranked_ballot(
        election_id=ballot.election_id,
        voter_id=ballot.voter_id,
        ranking=ballot.ranking,
        timestamp=ballot.timestamp
    )