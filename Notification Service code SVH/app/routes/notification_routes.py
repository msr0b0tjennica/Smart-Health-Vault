from typing import Optional
from fastapi import APIRouter
from app.models.notification_models import (
    SendNotification,
    BulkSendNotification,
    SubscriptionPreferences,
    UpdateSubscriptionPreferences,
    DomainEvent,
    Reminder,
    UpdateReminder,
)
from app.managers.notification_manager import NotificationManager

router = APIRouter()
manager = NotificationManager()

# Health
@router.get("/health")
async def health():
    return {"status": "ok", "service": "notification"}

# Notifications CRUD
@router.post("/notifications/send")
async def send_notification(payload: SendNotification):
    return manager.send(payload.dict())

@router.post("/notifications/send-bulk")
async def send_bulk(payload: BulkSendNotification):
    return manager.bulk_send(payload.dict())

@router.get("/notifications/{notification_id}")
async def get_notification(notification_id: str):
    return manager.get(notification_id) or {"error": "not_found"}

@router.get("/notifications")
async def list_notifications(user_id: Optional[str] = None, type: Optional[str] = None, status: Optional[str] = None):
    return manager.list({"user_id": user_id, "type": type, "status": status})

@router.post("/notifications/{notification_id}/mark-read")
async def mark_read(notification_id: str):
    return manager.mark_read(notification_id)

@router.delete("/notifications/{notification_id}")
async def delete_notification(notification_id: str):
    return manager.delete(notification_id)

# Subscriptions / Preferences
@router.get("/subscriptions/{user_id}")
async def get_subscription(user_id: str):
    return manager.get_subscription(user_id)

@router.post("/subscriptions/{user_id}")
async def upsert_subscription(user_id: str, payload: UpdateSubscriptionPreferences):
    return manager.upsert_subscription(user_id, payload.dict())

# Events ingestion (from other services)
@router.post("/events")
async def ingest_event(event: DomainEvent):
    return manager.ingest_event(event.dict())

# Reminders
@router.post("/reminders")
async def create_reminder(payload: Reminder):
    return manager.create_reminder(payload.dict())

@router.get("/reminders")
async def list_reminders(user_id: Optional[str] = None):
    return manager.list_reminders(user_id)

@router.put("/reminders/{reminder_id}")
async def update_reminder(reminder_id: str, payload: UpdateReminder):
    return manager.update_reminder(reminder_id, payload.dict())

@router.delete("/reminders/{reminder_id}")
async def delete_reminder(reminder_id: str):
    return manager.delete_reminder(reminder_id)
