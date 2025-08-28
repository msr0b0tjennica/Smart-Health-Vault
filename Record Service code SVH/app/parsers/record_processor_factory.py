from app.parsers.pdf_processor import PDFProcessor
from app.parsers.image_processor import ImageProcessor
from app.parsers.text_processor import TextProcessor
from app.parsers.dicom_processor import DICOMProcessor

class RecordProcessorFactory:
    @staticmethod
    def get_processor(file_type: str):
        ft = (file_type or "").lower()
        if ft in ("jpg", "jpeg", "png"):
            return ImageProcessor()
        elif ft == "pdf":
            return PDFProcessor()
        elif ft in ("dcm", "dicom"):
            return DICOMProcessor()
        elif ft in ("txt",):
            return TextProcessor()
        else:
            raise ValueError(f"Unsupported file type/extension: {file_type}")
