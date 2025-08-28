from fastapi import APIRouter
from typing import Optional
from app.models.ml_models import SummarizeRequest, PredictRiskRequest, NERRequest, BatchJobRequest
from app.managers.ml_manager import MLManager

router = APIRouter()
manager = MLManager()

@router.post("/ml/ocr")
async def run_ocr(record_id: Optional[str] = None):
    return manager.ocr({"record_id": record_id})

@router.post("/ml/ner")
async def ner_extract(payload: NERRequest):
    return manager.ner(payload.dict())

@router.post("/ml/summarize")
async def summarize_record(payload: SummarizeRequest):
    return manager.summarize(payload.dict())

@router.post("/ml/predict-risk")
async def predict_risk(payload: PredictRiskRequest):
    return manager.predict_risk(payload.dict())

@router.post("/ml/abnormal-detection")
async def abnormal_detection(payload: NERRequest):
    return manager.abnormal_detection(payload.dict())

@router.post("/ml/jobs")
async def submit_batch_job(payload: BatchJobRequest):
    return manager.submit_job(payload.tasks)

@router.get("/ml/jobs/{job_id}")
async def get_job_status(job_id: str):
    return manager.get_job_status(job_id)

@router.get("/ml/models")
async def list_models():
    return manager.list_models()

@router.post("/ml/models/{model_id}/activate")
async def activate_model(model_id: str):
    return manager.activate_model(model_id)

@router.post("/ml/feedback")
async def submit_model_feedback(data: dict):
    return manager.feedback(data)
