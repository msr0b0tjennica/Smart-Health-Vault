from pydantic import BaseModel, Field
from typing import Optional, List, Dict

class Appointment(BaseModel):
    appointment_id: Optional[str] = None
    user_id: str
    doctor_id: str
    member_id: Optional[str] = None
    start_time: str  # ISO8601
    end_time: Optional[str] = None
    status: str = "scheduled"  # scheduled|completed|canceled|no_show
    notes: Optional[str] = None

class UpdateAppointment(BaseModel):
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    status: Optional[str] = None
    notes: Optional[str] = None

class CreateSession(BaseModel):
    appointment_id: str

class JoinSession(BaseModel):
    user_id: str
    role: str  # doctor|patient|staff

class ChatMessage(BaseModel):
    sender_id: str
    content: str

class Attachment(BaseModel):
    record_id: Optional[str] = None
    name: Optional[str] = None
    url: Optional[str] = None

class Consent(BaseModel):
    user_id: str
    appointment_id: Optional[str] = None
    consent_type: str = "telemedicine"
    granted: bool = True

