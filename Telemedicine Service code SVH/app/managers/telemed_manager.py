from typing import Dict, Any, List

class TelemedManager:
    """Placeholder manager for telemedicine operations."""

    def create_appointment(self, appt: Dict[str, Any]) -> Dict[str, Any]:
        appt.setdefault("appointment_id", "appt_demo_001")
        appt.setdefault("status", "scheduled")
        return appt

    def get_appointment(self, appointment_id: str) -> Dict[str, Any]:
        return {"appointment_id": appointment_id, "status": "scheduled"}

    def update_appointment(self, appointment_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
        updates["appointment_id"] = appointment_id
        return updates

    def cancel_appointment(self, appointment_id: str) -> Dict[str, Any]:
        return {"appointment_id": appointment_id, "status": "canceled"}

    def list_appointments(self, filters: Dict[str, Any]) -> List[Dict[str, Any]]:
        return [{"appointment_id": "appt_demo_001", "status": filters.get("status", "scheduled")}]

    def create_session(self, appointment_id: str) -> Dict[str, Any]:
        return {"session_id": "sess_demo_001", "appointment_id": appointment_id, "join_url": "https://demo.local/join/sess_demo_001"}

    def join_session(self, session_id: str, user_id: str, role: str) -> Dict[str, Any]:
        return {"session_id": session_id, "user_id": user_id, "role": role, "token": "demo_token"}

    def end_session(self, session_id: str) -> Dict[str, Any]:
        return {"session_id": session_id, "status": "ended"}

    def send_message(self, session_id: str, message: Dict[str, Any]) -> Dict[str, Any]:
        message.setdefault("message_id", "msg_demo_001")
        message["session_id"] = session_id
        return message

    def list_messages(self, session_id: str) -> List[Dict[str, Any]]:
        return [{"message_id": "msg_demo_001", "session_id": session_id, "content": "Hello"}]

    def upload_attachment(self, session_id: str, attachment: Dict[str, Any]) -> Dict[str, Any]:
        attachment.setdefault("attachment_id", "att_demo_001")
        attachment["session_id"] = session_id
        return attachment

    def list_attachments(self, session_id: str) -> List[Dict[str, Any]]:
        return [{"attachment_id": "att_demo_001", "session_id": session_id, "name": "report.pdf"}]

    def record_consent(self, data: Dict[str, Any]) -> Dict[str, Any]:
        data.setdefault("consent_id", "consent_demo_001")
        return data

    def list_call_logs(self) -> List[Dict[str, Any]]:
        return [{"session_id": "sess_demo_001", "duration": 900}]
