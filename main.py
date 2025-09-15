from fastapi import FastAPI
from Routes.routes import router as voter_router
from Routes.candidate_routes import router as candidate_router
from Routes.vote_routes import router as vote_router
from Routes.result_routes import router as result_router
from Routes.ballot_routes import router as ballot_router
from Routes.homomorphic_routes import router as homomorphic_router
from Routes.alanytics_routes import router as analytics_router
from Controller.audit_controller import plan_audit, AuditPlanRequest, AuditPlanResponse
from Routes.audit_routes import router as audit_router

app = FastAPI(title="Epoch Warrior Voter API")

# Include router
app.include_router(voter_router, prefix="/api")
app.include_router(candidate_router, prefix="/api")

app.include_router(vote_router, prefix="/api")
app.include_router(result_router, prefix="/api")
app.include_router(ballot_router, prefix="/api")
app.include_router(homomorphic_router, prefix="/api")
app.include_router(analytics_router, prefix="/api")
app.include_router(audit_router, prefix="/api")