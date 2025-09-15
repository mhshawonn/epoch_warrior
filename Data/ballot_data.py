from typing import List
from Model.ballot_model import Ballot
from datetime import datetime

# Dummy ballots
ballots_db: List[Ballot] = [
    Ballot(
        ballot_id="b_1a2b3c",
        election_id="nat-2025",
        status="accepted",
        nullifier="0xabc123",
        anchored_at=datetime(2025, 9, 15, 8, 30, 0)
    ),
    Ballot(
        ballot_id="b_4d5e6f",
        election_id="nat-2025",
        status="accepted",
        nullifier="0xdef456",
        anchored_at=datetime(2025, 9, 15, 8, 35, 0)
    )
]

# Already used nullifiers
nullifiers_seen: set = {"0xabc123", "0xdef456"}
