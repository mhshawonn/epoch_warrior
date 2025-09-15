from pydantic import BaseModel, Field, validator

class Voter(BaseModel):
    voter_id: int
    name: str
    age: int
    has_voted: bool = False

    @validator("age")
    def check_age(cls, v):
        if v < 18:
            raise ValueError("Voter must be at least 18 years old")
        return v
    
    
class VoterUpdate(BaseModel):
    name: str
    age: int
    has_voted: bool = False

    @validator("age")
    def check_age(cls, v):
        if v < 18:
            raise ValueError(f"invalid age: {v}, must be 18 or older")
        return v