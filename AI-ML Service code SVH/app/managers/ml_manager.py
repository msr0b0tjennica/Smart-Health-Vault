from typing import Dict, Any, List

class MLManager:
    """Placeholder manager for ML operations. Replace with real implementations."""

    def ocr(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        return {"text": "(demo) OCR not implemented; supply record_id or file."}

    def ner(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        return {"entities": [
            {"type": "DOCTOR", "value": "Dr. Demo"},
            {"type": "HOSPITAL", "value": "Demo Hospital"}
        ]}

    def summarize(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        text = payload.get("text") or ""
        return {"summary": text[:140] + ("..." if len(text) > 140 else "")}

    def predict_risk(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        return {"risk_score": 0.23, "factors": ["demo_factor"]}

    def abnormal_detection(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        return {"abnormal_flags": []}

    def list_models(self) -> List[Dict[str, Any]]:
        return [
            {"model_id": "ocr-v1", "task": "ocr", "active": True},
            {"model_id": "ner-v1", "task": "ner", "active": True},
        ]

    def activate_model(self, model_id: str) -> Dict[str, Any]:
        return {"model_id": model_id, "status": "activated (demo)"}

    def submit_job(self, tasks: List[dict]) -> Dict[str, Any]:
        return {"job_id": "job_demo_123", "status": "queued", "count": len(tasks)}

    def get_job_status(self, job_id: str) -> Dict[str, Any]:
        return {"job_id": job_id, "status": "completed", "result": {}}

    def feedback(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return {"status": "received"}
