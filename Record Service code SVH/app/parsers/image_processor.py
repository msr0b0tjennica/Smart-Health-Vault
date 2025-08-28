from PIL import Image
import pytesseract
from datetime import datetime
from app.models.record_model import RecordModel
from app.parsers.record_processor_interface import IRecordProcessor

class ImageProcessor(IRecordProcessor):
    def process(self, file_path: str) -> RecordModel:
        image = Image.open(file_path)
        text_content = pytesseract.image_to_string(image)

        return RecordModel(
            record_id="img_" + str(hash(file_path)),
            content=text_content,
            file_path=file_path,
            created_at=datetime.now()
        )
