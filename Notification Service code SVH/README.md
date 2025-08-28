# Notification Service (SVH)

FastAPI microservice for user notifications, reminders, and subscription preferences.

## Run

```bash
python run.py
```

Docs: http://127.0.0.1:8005/docs

## Endpoints (stubs)
- GET  /health
- POST /notifications/send
- POST /notifications/send-bulk
- GET  /notifications/{notification_id}
- GET  /notifications?user_id=&type=&status=
- POST /notifications/{notification_id}/mark-read
- DELETE /notifications/{notification_id}
- GET  /subscriptions/{user_id}
- POST /subscriptions/{user_id}
- POST /events
- POST /reminders
- GET  /reminders?user_id=
- PUT  /reminders/{reminder_id}
- DELETE /reminders/{reminder_id}
