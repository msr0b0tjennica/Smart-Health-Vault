from dataclasses import dataclass
from datetime import datetime

@dataclass
class RecordModel:
    record_id: str
    content: str
    file_path: str
    created_at: datetime
