from pydantic import BaseModel, Field
from typing import Optional, List, Dict

class DoctorProfile(BaseModel):
    doctor_id: Optional[str] = None
    name: str
    specialty: Optional[str] = None
    location: Optional[str] = None
    languages: List[str] = Field(default_factory=list)
    bio: Optional[str] = None

class Availability(BaseModel):
    doctor_id: str
    slots: List[Dict] = Field(default_factory=list)  # e.g., [{"date":"2025-09-01","time":"10:00","duration":30}]

class BookingRequest(BaseModel):
    doctor_id: str
    user_id: str
    member_id: Optional[str] = None
    slot: Dict
    notes: Optional[str] = None
    record_ids: List[str] = Field(default_factory=list)

class ClinicalNote(BaseModel):
    doctor_id: str
    user_id: str
    content: str

class Prescription(BaseModel):
    doctor_id: str
    user_id: str
    meds: List[Dict] = Field(default_factory=list)  # [{name, dosage, frequency}]

class LabOrder(BaseModel):
    doctor_id: str
    user_id: str
    tests: List[str] = Field(default_factory=list)
