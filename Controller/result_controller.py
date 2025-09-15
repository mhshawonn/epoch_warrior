from typing import List
from Data.data import candidates_db

def get_voting_results():
    # Sort candidates by votes descending
    sorted_candidates = sorted(candidates_db, key=lambda c: c.votes, reverse=True)

    # Format response
    results = [
        {
            "candidate_id": c.candidate_id,
            "name": c.name,
            "votes": c.votes
        } for c in sorted_candidates
    ]

    return {"results": results}


from Data.data import candidates_db

def get_winners():
    if not candidates_db:
        return {"winners": []}

    max_votes = max(c.votes for c in candidates_db)

    winners = [c for c in candidates_db if c.votes == max_votes]

    return {
        "winners": [
            {
                "candidate_id": c.candidate_id,
                "name": c.name,
                "votes": c.votes
            } for c in winners
        ]
    }