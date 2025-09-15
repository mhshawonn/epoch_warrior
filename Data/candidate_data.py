from typing import List
from Model.candidate import Candidate

# Dummy initial candidate list
candidates_db: List[Candidate] = [
    Candidate(candidate_id=1, name="John Doe", party="Green Party"),
    Candidate(candidate_id=2, name="Jane Smith", party="Blue Party")
]
