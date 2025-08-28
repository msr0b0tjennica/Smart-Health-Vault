from dataclasses import asdict
from app.models.record_model import RecordModel

class RecordParser:
    @staticmethod
    def to_json(record: RecordModel) -> dict:
        return asdict(record)

    @staticmethod
    def from_json(data: dict) -> RecordModel:
        return RecordModel(**data)
