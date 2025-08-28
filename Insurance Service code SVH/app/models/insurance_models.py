from typing import List, Optional, Literal, Dict
from pydantic import BaseModel, Field

class Plan(BaseModel):
    id: str
    insurer: str
    name: str
    sum_insured_min: int
    sum_insured_max: int
    premium_min: float
    premium_max: float
    deductible: Optional[int] = None
    riders: List[str] = Field(default_factory=list)
    eligibility: Optional[str] = None
    exclusions: List[str] = Field(default_factory=list)

class PlanFilters(BaseModel):
    insurer: Optional[str] = None
    min_coverage: Optional[int] = None
    max_premium: Optional[float] = None
    deductible: Optional[int] = None
    rider: Optional[str] = None

class QuoteMember(BaseModel):
    age: int
    relationship: Literal["self", "spouse", "child", "parent", "other"] = "self"

class QuoteRequest(BaseModel):
    user_id: str
    city: Optional[str] = None
    sum_insured: int
    deductible: Optional[int] = None
    riders: List[str] = Field(default_factory=list)
    members: List[QuoteMember]

class RecommendationRequest(BaseModel):
    user_id: str
    budget: Optional[float] = None
    preferences: Dict = Field(default_factory=dict)  # e.g., network_hospitals, room_cap
    risk_profile: Dict = Field(default_factory=dict)  # from AI/ML service

class CompareRequest(BaseModel):
    plan_ids: List[str]

class ApplicationCreate(BaseModel):
    user_id: str
    plan_id: str
    proposer_details_ref: str  # reference to user/record data
    insured_members: List[QuoteMember]
    consents: Dict  # consent flags/time

class ApplicationDoc(BaseModel):
    document_ref: str  # reference to a record asset
    type: Optional[str] = None

class Policy(BaseModel):
    id: str
    user_id: str
    plan_id: str
    policy_no: str
    status: Literal["active", "expired", "lapsed", "pending"] = "pending"
    effective_date: Optional[str] = None
    expiry_date: Optional[str] = None
    premium: Optional[float] = None
    provider_ref: Optional[str] = None

class ClaimCreate(BaseModel):
    policy_id: str
    type: Literal["cashless", "reimbursement"]
    description: Optional[str] = None

class WebhookEvent(BaseModel):
    provider: str
    event_type: str
    payload: Dict
