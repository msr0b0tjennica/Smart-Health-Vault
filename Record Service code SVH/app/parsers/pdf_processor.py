import PyPDF2
from datetime import datetime
from app.models.record_model import RecordModel
from app.parsers.record_processor_interface import IRecordProcessor

class PDFProcessor(IRecordProcessor):
    def process(self, file_path: str) -> RecordModel:
        text_content = ""
        with open(file_path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                text_content += page.extract_text() or ""

        return RecordModel(
            record_id="pdf_" + str(hash(file_path)),
            content=text_content,
            file_path=file_path,
            created_at=datetime.now()
        )
