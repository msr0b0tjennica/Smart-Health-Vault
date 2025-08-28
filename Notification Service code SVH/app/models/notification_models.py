from typing import List, Optional, Literal, Dict
from pydantic import BaseModel, Field

NotificationChannel = Literal["push", "email", "sms"]
NotificationType = Literal[
    "general",
    "appointment",
    "vaccine",
    "lab_result",
    "suspicious_login",
    "reminder",
    "system_alert",
]

class SendNotification(BaseModel):
    user_id: str
    title: str
    message: str
    type: NotificationType = "general"
    channels: List[NotificationChannel] = Field(default_factory=lambda: ["push"]) 
    metadata: Optional[Dict] = None

class BulkSendNotification(BaseModel):
    user_ids: List[str]
    title: str
    message: str
    type: NotificationType = "general"
    channels: List[NotificationChannel] = Field(default_factory=lambda: ["push"]) 
    metadata: Optional[Dict] = None

class NotificationRecord(BaseModel):
    id: str
    user_id: str
    title: str
    message: str
    type: NotificationType
    channels: List[NotificationChannel]
    read: bool = False

class SubscriptionPreferences(BaseModel):
    user_id: str
    enabled: bool = True
    channels: List[NotificationChannel] = Field(default_factory=lambda: ["push"]) 
    mute_types: List[NotificationType] = Field(default_factory=list)
    timezone: Optional[str] = None

class UpdateSubscriptionPreferences(BaseModel):
    enabled: Optional[bool] = None
    channels: Optional[List[NotificationChannel]] = None
    mute_types: Optional[List[NotificationType]] = None
    timezone: Optional[str] = None

class DomainEvent(BaseModel):
    event: Literal[
        "appointment_created",
        "appointment_upcoming",
        "vaccine_due",
        "lab_ready",
        "suspicious_login",
        "system_downtime",
    ]
    user_id: str
    payload: Optional[Dict] = None

class Reminder(BaseModel):
    user_id: str
    title: str
    message: str
    due_at_iso: str  # ISO8601 string, e.g., 2025-08-26T10:00:00Z
    recurrence: Optional[Literal["none", "daily", "weekly", "monthly"]] = "none"
    type: NotificationType = "reminder"

class UpdateReminder(BaseModel):
    title: Optional[str] = None
    message: Optional[str] = None
    due_at_iso: Optional[str] = None
    recurrence: Optional[Literal["none", "daily", "weekly", "monthly"]] = None
