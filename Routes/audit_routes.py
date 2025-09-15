# Route: audit_routes.py
from fastapi import APIRouter
from Controller.audit_controller import plan_audit, AuditPlanRequest, AuditPlanResponse

router = APIRouter()

@router.post("/audits/plan", response_model=AuditPlanResponse)
def create_audit_plan(request: AuditPlanRequest):
    return plan_audit(request)
