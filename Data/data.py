from typing import List
from Model.voter_model import Voter
from Model.candidate import Candidate
from Model.vote_model import Vote


voters_db: List[Voter] = [
    Voter(voter_id=1, name="Alice", age=30),
    Voter(voter_id=2, name="Bob", age=25),
    Voter(voter_id=3, name="Charlie", age=22)
]


# Candidates
candidates_db: List[Candidate] = [
    Candidate(candidate_id=1, name="John Doe", party="Green Party", votes=0),
    Candidate(candidate_id=2, name="Jane Smith", party="Blue Party", votes=0),
    Candidate(candidate_id=3, name="Bob Johnson", party="Green Party", votes=7),

]

# Votes
votes_db = [
    Vote(vote_id=101, voter_id=1, candidate_id=2, timestamp="2025-09-10T10:30:00Z")
]


from typing import List
from Model.ballot_model import RankedBallot

ranked_ballots_db: List[RankedBallot] = []
