from fastapi import FastAPI
from Routes.routes import router as voter_router

app = FastAPI(title="Epoch Warrior Voter API")

# Include router
app.include_router(voter_router, prefix="/api")
