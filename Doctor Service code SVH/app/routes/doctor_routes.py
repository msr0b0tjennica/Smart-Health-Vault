from fastapi import APIRouter
from typing import Optional
from app.models.doctor_models import DoctorProfile, Availability, BookingRequest, ClinicalNote, Prescription, LabOrder
from app.managers.doctor_manager import DoctorManager

router = APIRouter()
manager = DoctorManager()

# Profiles & Discovery
@router.post("/doctors")
async def create_doctor_profile(profile: DoctorProfile):
    return manager.create_doctor(profile.dict())

@router.get("/doctors/{doctor_id}")
async def get_doctor_profile(doctor_id: str):
    return manager.get_doctor(doctor_id)

@router.put("/doctors/{doctor_id}")
async def update_doctor_profile(doctor_id: str, profile: DoctorProfile):
    return manager.update_doctor(doctor_id, profile.dict())

@router.delete("/doctors/{doctor_id}")
async def delete_doctor_profile(doctor_id: str):
    return manager.delete_doctor(doctor_id)

@router.get("/doctors")
async def list_doctors(specialty: Optional[str] = None, location: Optional[str] = None, language: Optional[str] = None, q: Optional[str] = None):
    return manager.list_doctors({"specialty": specialty, "location": location, "language": language, "q": q})

# Availability & Booking
@router.get("/doctors/{doctor_id}/availability")
async def get_availability(doctor_id: str):
    return manager.get_availability(doctor_id)

@router.put("/doctors/{doctor_id}/availability")
async def update_availability(doctor_id: str, payload: Availability):
    return manager.update_availability(doctor_id, payload.slots)

@router.post("/doctors/{doctor_id}/bookings")
async def create_booking(doctor_id: str, payload: BookingRequest):
    data = payload.dict()
    data["doctor_id"] = doctor_id
    return manager.create_booking(data)

@router.get("/doctors/{doctor_id}/bookings")
async def list_bookings(doctor_id: str):
    return manager.list_bookings(doctor_id)

# In-consult artifacts
@router.post("/doctors/{doctor_id}/notes")
async def create_clinical_note(doctor_id: str, payload: ClinicalNote):
    data = payload.dict()
    data["doctor_id"] = doctor_id
    return manager.create_note(data)

@router.get("/doctors/{doctor_id}/notes")
async def list_clinical_notes(doctor_id: str):
    return manager.list_notes(doctor_id)

@router.post("/doctors/{doctor_id}/prescriptions")
async def create_prescription(doctor_id: str, payload: Prescription):
    data = payload.dict()
    data["doctor_id"] = doctor_id
    return manager.create_prescription(data)

@router.get("/doctors/{doctor_id}/prescriptions")
async def list_prescriptions(doctor_id: str):
    return manager.list_prescriptions(doctor_id)

@router.post("/doctors/{doctor_id}/lab-orders")
async def create_lab_order(doctor_id: str, payload: LabOrder):
    data = payload.dict()
    data["doctor_id"] = doctor_id
    return manager.create_lab_order(data)

@router.get("/doctors/{doctor_id}/lab-orders")
async def list_lab_orders(doctor_id: str):
    return manager.list_lab_orders(doctor_id)
