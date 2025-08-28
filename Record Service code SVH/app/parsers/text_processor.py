from datetime import datetime
from app.models.record_model import RecordModel
from app.parsers.record_processor_interface import IRecordProcessor

class TextProcessor(IRecordProcessor):
    def process(self, file_path: str) -> RecordModel:
        with open(file_path, "r", encoding="utf-8") as f:
            text_content = f.read()

        return RecordModel(
            record_id="txt_" + str(hash(file_path)),
            content=text_content,
            file_path=file_path,
            created_at=datetime.now()
        )
