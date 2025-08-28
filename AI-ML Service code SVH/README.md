# AI/ML Service (SVH)

FastAPI microservice providing AI/ML utilities for SmartHealthVault.

## Run

```bash
python run.py
```

Serves at http://127.0.0.1:8002 (auto-reload).

## Endpoints (stubs)
- POST /ml/ocr
- POST /ml/ner
- POST /ml/summarize
- POST /ml/predict-risk
- POST /ml/abnormal-detection
- POST /ml/jobs
- GET  /ml/jobs/{job_id}
- GET  /ml/models
- POST /ml/models/{model_id}/activate
- POST /ml/feedback

## Notes
- Endpoints return placeholder data. Replace logic in `app/managers/ml_manager.py` with real implementations.
- Keep imports under `app.*` to match existing services pattern.
