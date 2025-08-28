from typing import Dict, Any, List

class DoctorManager:
    """Placeholder manager for doctor operations."""

    def create_doctor(self, profile: Dict[str, Any]) -> Dict[str, Any]:
        profile.setdefault("doctor_id", "doc_demo_001")
        return profile

    def get_doctor(self, doctor_id: str) -> Dict[str, Any]:
        return {"doctor_id": doctor_id, "name": "Dr. Demo", "specialty": "General"}

    def update_doctor(self, doctor_id: str, profile: Dict[str, Any]) -> Dict[str, Any]:
        profile["doctor_id"] = doctor_id
        return profile

    def delete_doctor(self, doctor_id: str) -> Dict[str, Any]:
        return {"deleted": True, "doctor_id": doctor_id}

    def list_doctors(self, filters: Dict[str, Any]) -> List[Dict[str, Any]]:
        return [{"doctor_id": "doc_demo_001", "name": "Dr. Demo", "specialty": filters.get("specialty", "General")}]

    def get_availability(self, doctor_id: str) -> Dict[str, Any]:
        return {"doctor_id": doctor_id, "slots": []}

    def update_availability(self, doctor_id: str, slots: List[Dict[str, Any]]) -> Dict[str, Any]:
        return {"doctor_id": doctor_id, "slots": slots}

    def create_booking(self, booking: Dict[str, Any]) -> Dict[str, Any]:
        booking.setdefault("booking_id", "book_demo_001")
        booking["status"] = "confirmed"
        return booking

    def list_bookings(self, doctor_id: str) -> List[Dict[str, Any]]:
        return [{"booking_id": "book_demo_001", "doctor_id": doctor_id, "status": "confirmed"}]

    def create_note(self, note: Dict[str, Any]) -> Dict[str, Any]:
        note.setdefault("note_id", "note_demo_001")
        return note

    def list_notes(self, doctor_id: str) -> List[Dict[str, Any]]:
        return [{"note_id": "note_demo_001", "doctor_id": doctor_id, "content": "Follow up in 2 weeks"}]

    def create_prescription(self, data: Dict[str, Any]) -> Dict[str, Any]:
        data.setdefault("prescription_id", "rx_demo_001")
        return data

    def list_prescriptions(self, doctor_id: str) -> List[Dict[str, Any]]:
        return [{"prescription_id": "rx_demo_001", "doctor_id": doctor_id, "meds": []}]

    def create_lab_order(self, data: Dict[str, Any]) -> Dict[str, Any]:
        data.setdefault("order_id", "lab_demo_001")
        return data

    def list_lab_orders(self, doctor_id: str) -> List[Dict[str, Any]]:
        return [{"order_id": "lab_demo_001", "doctor_id": doctor_id, "tests": ["CBC"]}]
