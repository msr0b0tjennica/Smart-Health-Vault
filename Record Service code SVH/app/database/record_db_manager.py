import sqlite3
from typing import List, Optional
from app.models.record_model import RecordModel
from app.database.record_db_interface import IRecordDatabase

class SQLiteRecordDatabase(IRecordDatabase):
    def __init__(self, db_path="records.db"):
        self.db_path = db_path
        self._create_table()

    def _create_table(self):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS records (
            record_id TEXT PRIMARY KEY,
            content TEXT,
            file_path TEXT,
            created_at TEXT
        )
        """)
        conn.commit()
        conn.close()

    def save_record(self, record: RecordModel):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("INSERT INTO records VALUES (?, ?, ?, ?)",
                  (record.record_id, record.content, record.file_path, str(record.created_at)))
        conn.commit()
        conn.close()

    def fetch_record(self, record_id: str) -> RecordModel:
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("SELECT * FROM records WHERE record_id=?", (record_id,))
        row = c.fetchone()
        conn.close()
        if row:
            return RecordModel(record_id=row[0], content=row[1], file_path=row[2], created_at=row[3])
        return None

    def delete_record(self, record_id: str) -> bool:
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("DELETE FROM records WHERE record_id=?", (record_id,))
        deleted = c.rowcount > 0
        conn.commit()
        conn.close()
        return deleted

    def update_record(self, record_id: str, new_record: RecordModel) -> bool:
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute("UPDATE records SET content=?, file_path=?, created_at=? WHERE record_id=?",
                  (new_record.content, new_record.file_path, str(new_record.created_at), record_id))
        updated = c.rowcount > 0
        conn.commit()
        conn.close()
        return updated

    def list_records(self, start: Optional[str] = None, end: Optional[str] = None) -> List[RecordModel]:
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        base_query = "SELECT * FROM records"
        conditions = []
        params = []
        if start and end:
            conditions.append("created_at BETWEEN ? AND ?")
            params.extend([start, end])
        elif start:
            conditions.append("created_at >= ?")
            params.append(start)
        elif end:
            conditions.append("created_at <= ?")
            params.append(end)
        if conditions:
            base_query += " WHERE " + " AND ".join(conditions)
        base_query += " ORDER BY created_at ASC"
        c.execute(base_query, params)
        rows = c.fetchall()
        conn.close()
        return [
            RecordModel(record_id=row[0], content=row[1], file_path=row[2], created_at=row[3])
            for row in rows
        ]
