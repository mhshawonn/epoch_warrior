from typing import List, Dict
from Data.data import voters_db

def dp_histogram(election_id: str, query: Dict, epsilon: float, delta: float):
    # filter
    filtered_voters = [
        v for v in voters_db
        if query.get("filter", {}).get("has_voted", True) == v.has_voted
    ]
    
    # histogram buckets
    buckets = query.get("buckets", [])
    dimension = query.get("dimension")
    
    histogram = {b: 0 for b in buckets}
    
    for v in filtered_voters:
        age = v.age
        for b in buckets:
            min_age, max_age = map(int, b.split('-')) if '-' in b else (int(b[:-1]), int(b[:-1]))
            if min_age <= age <= max_age:
                histogram[b] += 1
                break
    
    return {
        "election_id": election_id,
        "query": query,
        "histogram": histogram,
        "epsilon": epsilon,
        "delta": delta
    }
