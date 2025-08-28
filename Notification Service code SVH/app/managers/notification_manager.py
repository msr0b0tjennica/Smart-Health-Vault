import uuid
from typing import Dict, List, Optional

class NotificationManager:
    def __init__(self):
        self.notifications: Dict[str, Dict] = {}
        self.user_index: Dict[str, List[str]] = {}
        self.subscriptions: Dict[str, Dict] = {}
        self.reminders: Dict[str, Dict] = {}

    # Notifications
    def send(self, data: Dict) -> Dict:
        notif_id = str(uuid.uuid4())
        record = {
            "id": notif_id,
            **data,
            "read": False,
        }
        self.notifications[notif_id] = record
        self.user_index.setdefault(data["user_id"], []).append(notif_id)
        return {"id": notif_id, "status": "queued", "channels": data.get("channels", [])}

    def bulk_send(self, data: Dict) -> Dict:
        results = []
        for uid in data.get("user_ids", []):
            payload = {**data, "user_id": uid}
            results.append(self.send(payload))
        return {"sent": len(results), "results": results}

    def get(self, notif_id: str) -> Optional[Dict]:
        return self.notifications.get(notif_id)

    def list(self, filters: Dict) -> List[Dict]:
        user_id = filters.get("user_id")
        notif_ids = self.user_index.get(user_id, []) if user_id else list(self.notifications.keys())
        items = [self.notifications[i] for i in notif_ids]
        ntype = filters.get("type")
        status = filters.get("status")
        if ntype:
            items = [n for n in items if n.get("type") == ntype]
        if status == "unread":
            items = [n for n in items if not n.get("read")]
        return items

    def mark_read(self, notif_id: str) -> Dict:
        if notif_id in self.notifications:
            self.notifications[notif_id]["read"] = True
            return {"id": notif_id, "read": True}
        return {"error": "not_found"}

    def delete(self, notif_id: str) -> Dict:
        rec = self.notifications.pop(notif_id, None)
        if not rec:
            return {"error": "not_found"}
        uid = rec.get("user_id")
        if uid and uid in self.user_index:
            self.user_index[uid] = [i for i in self.user_index[uid] if i != notif_id]
        return {"id": notif_id, "deleted": True}

    # Subscriptions
    def upsert_subscription(self, user_id: str, updates: Dict) -> Dict:
        current = self.subscriptions.get(user_id, {"user_id": user_id, "enabled": True, "channels": ["push"], "mute_types": []})
        current.update({k: v for k, v in updates.items() if v is not None})
        self.subscriptions[user_id] = current
        return current

    def get_subscription(self, user_id: str) -> Dict:
        return self.subscriptions.get(user_id, {"user_id": user_id, "enabled": True, "channels": ["push"], "mute_types": []})

    # Events
    def ingest_event(self, evt: Dict) -> Dict:
        # Minimal event -> notification mapping
        mapping = {
            "appointment_created": {
                "title": "Appointment Confirmed",
                "message": "Your appointment has been scheduled.",
                "type": "appointment",
            },
            "appointment_upcoming": {
                "title": "Appointment Reminder",
                "message": "You have an appointment soon.",
                "type": "appointment",
            },
            "vaccine_due": {
                "title": "Vaccine Due",
                "message": "A vaccine is due. Please schedule.",
                "type": "vaccine",
            },
            "lab_ready": {
                "title": "Lab Results Ready",
                "message": "Your lab results are available.",
                "type": "lab_result",
            },
            "suspicious_login": {
                "title": "Security Alert",
                "message": "Suspicious login detected.",
                "type": "suspicious_login",
            },
            "system_downtime": {
                "title": "System Alert",
                "message": "Service disruption reported.",
                "type": "system_alert",
            },
        }
        template = mapping.get(evt.get("event"))
        if not template:
            return {"status": "ignored"}
        payload = {
            "user_id": evt.get("user_id"),
            "title": template["title"],
            "message": template["message"],
            "type": template["type"],
            "channels": ["push"],
            "metadata": evt.get("payload") or {},
        }
        return self.send(payload)

    # Reminders
    def create_reminder(self, data: Dict) -> Dict:
        rid = str(uuid.uuid4())
        rec = {"id": rid, **data}
        self.reminders[rid] = rec
        return rec

    def list_reminders(self, user_id: Optional[str]) -> List[Dict]:
        items = list(self.reminders.values())
        if user_id:
            items = [r for r in items if r.get("user_id") == user_id]
        return items

    def update_reminder(self, rid: str, updates: Dict) -> Dict:
        if rid not in self.reminders:
            return {"error": "not_found"}
        self.reminders[rid].update({k: v for k, v in updates.items() if v is not None})
        return self.reminders[rid]

    def delete_reminder(self, rid: str) -> Dict:
        if rid in self.reminders:
            self.reminders.pop(rid)
            return {"id": rid, "deleted": True}
        return {"error": "not_found"}
