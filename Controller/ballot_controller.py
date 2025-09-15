from datetime import datetime
import base64
from fastapi import HTTPException
from Data.ballot_data import ballots_db, nullifiers_seen
from Model.ballot_model import Ballot
import uuid
from Model.ballot_model import RankedBallot, RankedBallotResponse

def verify_zk_proof(zk_proof: str) -> bool:
    """
    Dummy verifier: real ZKP verification is complex and external
    Here we just check if it's base64 for demonstration
    """
    try:
        base64.b64decode(zk_proof)
        return True
    except Exception:
        return False

def submit_encrypted_ballot(election_id: str, ciphertext: str, zk_proof: str,
                            voter_pubkey: str, nullifier: str, signature: str) -> Ballot:
    
    # 1. Check nullifier (prevent double voting)
    if nullifier in nullifiers_seen:
        raise HTTPException(status_code=400, detail="voter already submitted a ballot (double voting prevented)")

    # 2. Verify ZK proof
    if not verify_zk_proof(zk_proof):
        raise HTTPException(status_code=400, detail="invalid zk proof")

    # 3. (Optional) Verify signature - skipped in dummy implementation

    # 4. Generate ballot_id and create ballot
    ballot_id = f"b_{uuid.uuid4().hex[:6]}"
    ballot = Ballot(
        ballot_id=ballot_id,
        election_id=election_id,
        status="accepted",
        nullifier=nullifier,
        anchored_at=datetime.utcnow()
    )

    # 5. Save
    ballots_db.append(ballot)
    nullifiers_seen.add(nullifier)

    return ballot


from Data.data import ranked_ballots_db
from typing import List

def submit_ranked_ballot(election_id: str, voter_id: int, ranking: List[int], timestamp: datetime) -> RankedBallotResponse:
    # Prevent double voting
    existing = [b for b in ranked_ballots_db if b.election_id == election_id and b.voter_id == voter_id]
    if existing:
        return RankedBallotResponse(
            ballot_id=str(existing[0].voter_id),
            status="already_submitted"
        )

    new_ballot = RankedBallot(
        election_id=election_id,
        voter_id=voter_id,
        ranking=ranking,
        timestamp=timestamp
    )
    ranked_ballots_db.append(new_ballot)

    return RankedBallotResponse(
        ballot_id="rb_" + str(uuid.uuid4().hex[:4]),
        status="accepted"
    )