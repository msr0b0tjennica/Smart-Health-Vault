from typing import List, Optional
from app.parsers.record_processor_factory import RecordProcessorFactory
from app.database.record_db_manager import SQLiteRecordDatabase
from app.models.record_model import RecordModel

class RecordManager:
    def __init__(self):
        self.db = SQLiteRecordDatabase()

    def create_record(self, file_type: str, file_path: str) -> RecordModel:
        processor = RecordProcessorFactory.get_processor(file_type)
        record = processor.process(file_path)
        self.db.save_record(record)
        return record

    def get_record(self, record_id: str) -> RecordModel:
        return self.db.fetch_record(record_id)

    def delete_record(self, record_id: str) -> bool:
        return self.db.delete_record(record_id)

    def update_record(self, record_id: str, file_type: str, file_path: str) -> bool:
        processor = RecordProcessorFactory.get_processor(file_type)
        new_record = processor.process(file_path)
        new_record.record_id = record_id
        return self.db.update_record(record_id, new_record)

    def list_records(self, start: Optional[str] = None, end: Optional[str] = None) -> List[RecordModel]:
        return self.db.list_records(start=start, end=end)
