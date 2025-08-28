from fastapi import APIRouter
from typing import Optional
from app.models.telemed_models import Appointment, UpdateAppointment, CreateSession, JoinSession, ChatMessage, Attachment, Consent
from app.managers.telemed_manager import TelemedManager

router = APIRouter()
manager = TelemedManager()

# Appointments
@router.post("/telemed/appointments")
async def create_appointment(payload: Appointment):
    return manager.create_appointment(payload.dict())

@router.get("/telemed/appointments/{appointment_id}")
async def get_appointment(appointment_id: str):
    return manager.get_appointment(appointment_id)

@router.put("/telemed/appointments/{appointment_id}")
async def update_appointment(appointment_id: str, updates: UpdateAppointment):
    return manager.update_appointment(appointment_id, {k: v for k, v in updates.dict().items() if v is not None})

@router.delete("/telemed/appointments/{appointment_id}")
async def cancel_appointment(appointment_id: str):
    return manager.cancel_appointment(appointment_id)

@router.get("/telemed/appointments")
async def list_appointments(user_id: Optional[str] = None, doctor_id: Optional[str] = None, status: Optional[str] = None, start: Optional[str] = None, end: Optional[str] = None):
    return manager.list_appointments({"user_id": user_id, "doctor_id": doctor_id, "status": status, "start": start, "end": end})

# Sessions & Messaging
@router.post("/telemed/sessions")
async def create_video_session(payload: CreateSession):
    return manager.create_session(payload.appointment_id)

@router.post("/telemed/sessions/{session_id}/join")
async def join_session(session_id: str, payload: JoinSession):
    return manager.join_session(session_id, payload.user_id, payload.role)

@router.post("/telemed/sessions/{session_id}/end")
async def end_session(session_id: str):
    return manager.end_session(session_id)

@router.post("/telemed/sessions/{session_id}/messages")
async def send_chat_message(session_id: str, payload: ChatMessage):
    return manager.send_message(session_id, payload.dict())

@router.get("/telemed/sessions/{session_id}/messages")
async def list_chat_messages(session_id: str):
    return manager.list_messages(session_id)

@router.post("/telemed/sessions/{session_id}/attachments")
async def upload_session_attachment(session_id: str, payload: Attachment):
    return manager.upload_attachment(session_id, payload.dict())

@router.get("/telemed/sessions/{session_id}/attachments")
async def list_session_attachments(session_id: str):
    return manager.list_attachments(session_id)

# Consent & Call logs
@router.post("/telemed/consent")
async def record_telemed_consent(payload: Consent):
    return manager.record_consent(payload.dict())

@router.get("/telemed/call-logs")
async def list_call_logs():
    return manager.list_call_logs()
