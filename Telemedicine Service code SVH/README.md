# Telemedicine Service (SVH)

FastAPI microservice for scheduling teleconsultations, video sessions, chat, attachments, and consent.

## Run

```bash
python run.py
```

Docs: http://127.0.0.1:8004/docs

## Endpoints (stubs)
- POST /telemed/appointments
- GET  /telemed/appointments/{appointment_id}
- PUT  /telemed/appointments/{appointment_id}
- DELETE /telemed/appointments/{appointment_id}
- GET  /telemed/appointments?user_id=&doctor_id=&status=&start=&end=
- POST /telemed/sessions
- POST /telemed/sessions/{session_id}/join
- POST /telemed/sessions/{session_id}/end
- POST /telemed/sessions/{session_id}/messages
- GET  /telemed/sessions/{session_id}/messages
- POST /telemed/sessions/{session_id}/attachments
- GET  /telemed/sessions/{session_id}/attachments
- POST /telemed/consent
- GET  /telemed/call-logs
