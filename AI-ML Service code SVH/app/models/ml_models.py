from pydantic import BaseModel, Field
from typing import Optional, List

class SummarizeRequest(BaseModel):
    record_id: Optional[str] = None
    text: Optional[str] = None

class PredictRiskRequest(BaseModel):
    profile_id: str
    vitals: dict = Field(default_factory=dict)
    history: dict = Field(default_factory=dict)

class NERRequest(BaseModel):
    record_id: Optional[str] = None
    text: Optional[str] = None

class BatchJobRequest(BaseModel):
    tasks: List[dict] = Field(default_factory=list)
