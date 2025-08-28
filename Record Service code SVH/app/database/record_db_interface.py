from abc import ABC, abstractmethod
from typing import List, Optional
from app.models.record_model import RecordModel

class IRecordDatabase(ABC):
    @abstractmethod
    def save_record(self, record: RecordModel):
        pass

    @abstractmethod
    def fetch_record(self, record_id: str) -> RecordModel:
        pass

    @abstractmethod
    def delete_record(self, record_id: str) -> bool:
        pass

    @abstractmethod
    def update_record(self, record_id: str, new_record: RecordModel) -> bool:
        pass

    @abstractmethod
    def list_records(self, start: Optional[str] = None, end: Optional[str] = None) -> List[RecordModel]:
        pass
