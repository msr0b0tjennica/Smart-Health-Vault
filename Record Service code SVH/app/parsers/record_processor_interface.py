from abc import ABC, abstractmethod
from app.models.record_model import RecordModel

class IRecordProcessor(ABC):
    @abstractmethod
    def process(self, file_path: str) -> RecordModel:
        """Process the input file and return a RecordModel."""
        raise NotImplementedError
