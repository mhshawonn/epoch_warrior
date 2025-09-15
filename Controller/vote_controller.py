from fastapi import HTTPException
from Data.data import voters_db, candidates_db, votes_db
from Model.vote_model import Vote
from datetime import datetime

def cast_vote(voter_id: int, candidate_id: int) -> Vote:
    # 1. Check if voter exists
    voter = next((v for v in voters_db if v.voter_id == voter_id), None)
    if not voter:
        raise HTTPException(status_code=404, detail=f"voter with id: {voter_id} was not found")

    # 2. Check if candidate exists
    candidate = next((c for c in candidates_db if c.candidate_id == candidate_id), None)
    if not candidate:
        raise HTTPException(status_code=404, detail=f"candidate with id: {candidate_id} was not found")

    # 3. Prevent double voting
    if voter.has_voted:
        raise HTTPException(status_code=400, detail=f"voter with id: {voter_id} has already voted")

    # 4. Cast the vote
    vote_id = len(votes_db) + 1
    timestamp = datetime.utcnow()  # use datetime object, NOT isoformat string

    new_vote = Vote(
        vote_id=vote_id,
        voter_id=voter_id,
        candidate_id=candidate_id,
        timestamp=timestamp
    )

    # Update voter and candidate
    voter.has_voted = True
    candidate.votes += 1

    # Save vote
    votes_db.append(new_vote)
    return new_vote



def get_vote_timeline(candidate_id: int):
    # Candidate এর জন্য সব votes filter করা
    timeline = [
        {
            "vote_id": v.vote_id,
            "timestamp": v.timestamp
        }
        for v in votes_db if v.candidate_id == candidate_id
    ]

    if not timeline:
        raise HTTPException(status_code=404, detail=f"No votes found for candidate_id: {candidate_id}")

    return {
        "candidate_id": candidate_id,
        "timeline": timeline
    }


def cast_weighted_vote(voter_id: int, candidate_id: int, weight: int) -> Vote:
    # 1. Validate voter
    voter = next((v for v in voters_db if v.voter_id == voter_id), None)
    if not voter:
        raise HTTPException(status_code=404, detail=f"Voter with id: {voter_id} not found")

    # 2. Validate candidate
    candidate = next((c for c in candidates_db if c.candidate_id == candidate_id), None)
    if not candidate:
        raise HTTPException(status_code=404, detail=f"Candidate with id: {candidate_id} not found")

    # 3. Prevent double voting
    if voter.has_voted:
        raise HTTPException(status_code=400, detail=f"Voter with id: {voter_id} has already voted")

    # 4. Cast weighted vote
    vote_id = len(votes_db) + 1
    timestamp = datetime.utcnow().isoformat()

    new_vote = Vote(
        vote_id=vote_id,
        voter_id=voter_id,
        candidate_id=candidate_id,
        timestamp=timestamp
    )

    # Update voter and candidate
    voter.has_voted = True
    candidate.votes += weight

    # Save vote
    votes_db.append(new_vote)
    return new_vote


def get_votes_in_range(candidate_id: int, from_str: str, to_str: str):
    try:
        from_dt = datetime.fromisoformat(from_str)
        to_dt = datetime.fromisoformat(to_str)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid datetime format, use ISO format")

    if from_dt > to_dt:
        raise HTTPException(status_code=400, detail="invalid interval: from > to")

    # Filter votes
    votes_in_range = [
        v for v in votes_db
        if v.candidate_id == candidate_id and from_dt <= datetime.fromisoformat(v.timestamp) <= to_dt
    ]

    votes_count = len(votes_in_range)

    return {
        "candidate_id": candidate_id,
        "from": from_str,
        "to": to_str,
        "votes_gained": votes_count
    }