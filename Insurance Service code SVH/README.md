# Insurance Service (SVH)

FastAPI microservice for plan discovery, AI recommendations, quotes, applications, policies, and claims.

## Run

```bash
python run.py
```

Docs: http://127.0.0.1:8006/docs

## Endpoints (stubs)
- GET  /health
- GET  /insurance/plans
- POST /insurance/recommendations
- POST /insurance/quotes
- POST /insurance/compare
- POST /insurance/applications
- GET  /insurance/applications/{application_id}
- POST /insurance/applications/{application_id}/documents
- POST /insurance/webhooks/{provider}
- GET  /insurance/policies?user_id=
- GET  /insurance/policies/{policy_id}
- POST /insurance/policies/{policy_id}/renew
- POST /insurance/claims
- GET  /insurance/claims/{claim_id}
- POST /insurance/claims/{claim_id}/documents
