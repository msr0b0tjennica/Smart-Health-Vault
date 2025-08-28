import pydicom
from datetime import datetime
from app.models.record_model import RecordModel
from app.parsers.record_processor_interface import IRecordProcessor

class DICOMProcessor(IRecordProcessor):
    def process(self, file_path: str) -> RecordModel:
        ds = pydicom.dcmread(file_path)
        text_content = str(ds)  # just dump metadata as text for now

        return RecordModel(
            record_id="dicom_" + str(hash(file_path)),
            content=text_content,
            file_path=file_path,
            created_at=datetime.now()
        )

