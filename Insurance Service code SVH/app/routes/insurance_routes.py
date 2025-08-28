from typing import Optional
from fastapi import APIRouter
from app.models.insurance_models import (
    PlanFilters,
    RecommendationRequest,
    QuoteRequest,
    CompareRequest,
    ApplicationCreate,
    ApplicationDoc,
    ClaimCreate,
    WebhookEvent,
)
from app.managers.insurance_manager import InsuranceManager

router = APIRouter()
manager = InsuranceManager()

# Health
@router.get("/health")
async def health():
    return {"status": "ok", "service": "insurance"}

# Plans and recommendations
@router.get("/insurance/plans")
async def list_plans(insurer: Optional[str] = None, min_coverage: Optional[int] = None, max_premium: Optional[float] = None, deductible: Optional[int] = None, rider: Optional[str] = None):
    return manager.list_plans({
        "insurer": insurer,
        "min_coverage": min_coverage,
        "max_premium": max_premium,
        "deductible": deductible,
        "rider": rider,
    })

@router.post("/insurance/recommendations")
async def recommendations(payload: RecommendationRequest):
    return manager.recommend(payload.dict())

@router.post("/insurance/quotes")
async def quotes(payload: QuoteRequest):
    return manager.get_quotes(payload.dict())

@router.post("/insurance/compare")
async def compare(payload: CompareRequest):
    return manager.compare(payload.plan_ids)

# Applications
@router.post("/insurance/applications")
async def create_application(payload: ApplicationCreate):
    return manager.create_application(payload.dict())

@router.get("/insurance/applications/{application_id}")
async def get_application(application_id: str):
    return manager.get_application(application_id) or {"error": "not_found"}

@router.post("/insurance/applications/{application_id}/documents")
async def add_application_document(application_id: str, payload: ApplicationDoc):
    return manager.add_application_doc(application_id, payload.dict())

# Webhooks (provider callbacks)
@router.post("/insurance/webhooks/{provider}")
async def webhook(provider: str, payload: WebhookEvent):
    return manager.webhook(provider, payload.event_type, payload.payload)

# Policies
@router.get("/insurance/policies")
async def list_policies(user_id: Optional[str] = None):
    return manager.list_policies(user_id)

@router.get("/insurance/policies/{policy_id}")
async def get_policy(policy_id: str):
    return manager.get_policy(policy_id) or {"error": "not_found"}

@router.post("/insurance/policies/{policy_id}/renew")
async def renew_policy(policy_id: str):
    return manager.renew_policy(policy_id)

# Claims (future)
@router.post("/insurance/claims")
async def create_claim(payload: ClaimCreate):
    return manager.create_claim(payload.dict())

@router.get("/insurance/claims/{claim_id}")
async def get_claim(claim_id: str):
    return manager.get_claim(claim_id) or {"error": "not_found"}

@router.post("/insurance/claims/{claim_id}/documents")
async def add_claim_document(claim_id: str, payload: ApplicationDoc):
    return manager.add_claim_doc(claim_id, payload.dict())
