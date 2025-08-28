import os
from dataclasses import asdict
from fastapi import APIRouter, UploadFile, File
from typing import Optional
from app.managers.record_manager import RecordManager

router = APIRouter()
manager = RecordManager()

@router.post("/records/")
async def create_record(file: UploadFile = File(...)):
    file_type = file.filename.split(".")[-1].lower()
    file_path = f"uploads/{file.filename}"
    os.makedirs("uploads", exist_ok=True)
    with open(file_path, "wb") as f:
        f.write(await file.read())
    record = manager.create_record(file_type, file_path)
    return asdict(record)

@router.get("/records/{record_id}")
async def get_record(record_id: str):
    record = manager.get_record(record_id)
    return asdict(record) if record else {"error": "Record not found"}

@router.delete("/records/{record_id}")
async def delete_record(record_id: str):
    deleted = manager.delete_record(record_id)
    return {"deleted": deleted}

@router.put("/records/{record_id}")
async def update_record(record_id: str, file: UploadFile = File(...)):
    file_type = file.filename.split(".")[-1].lower()
    file_path = f"uploads/{file.filename}"
    os.makedirs("uploads", exist_ok=True)
    with open(file_path, "wb") as f:
        f.write(await file.read())
    updated = manager.update_record(record_id, file_type, file_path)
    return {"updated": updated}

@router.get("/records/")
async def list_records(start: Optional[str] = None, end: Optional[str] = None):
    return [asdict(r) for r in manager.list_records(start=start, end=end)]
