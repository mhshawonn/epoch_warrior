from fastapi import HTTPException
from typing import List
from Model.candidate import Candidate
from Data.candidate_data import candidates_db
from Data.data import candidates_db

def create_candidate(candidate: Candidate) -> Candidate:
    for c in candidates_db:
        if c.candidate_id == candidate.candidate_id:
            raise HTTPException(status_code=400, detail=f"Candidate with id: {candidate.candidate_id} already exists")
    candidates_db.append(candidate)
    return candidate

def get_all_candidates() -> List[Candidate]:
    return candidates_db

def get_candidate_by_id(candidate_id: int) -> Candidate:
    for c in candidates_db:
        if c.candidate_id == candidate_id:
            return c
    raise HTTPException(status_code=404, detail=f"Candidate with id: {candidate_id} was not found")


from fastapi import HTTPException
from Data.data import candidates_db

def get_candidate_votes(candidate_id: int):
    candidate = next((c for c in candidates_db if c.candidate_id == candidate_id), None)
    if not candidate:
        raise HTTPException(status_code=404, detail=f"candidate with id: {candidate_id} was not found")

    # Response format
    return {
        "candidate_id": candidate.candidate_id,
        "votes": candidate.votes
    }


def get_candidates_by_party(party: str):
    # Debug print
    print("Party received ->", repr(party))

    # Filter by party (case-insensitive)
    filtered = [c for c in candidates_db if c.party.lower() == party.lower()]

    if not filtered:
        raise HTTPException(
            status_code=404,
            detail=f"No candidates found for party: {party}"
        )

    return filtered

