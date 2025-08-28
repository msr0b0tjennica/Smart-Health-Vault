# app/database/implementations/sqlite_user_db.py

import sqlite3
import uuid
from typing import List, Optional, Dict
from app.database.db_interface import IDatabase
from app.models.user_model import UserModel
from config import settings
from datetime import datetime

class SQLiteUserDatabase(IDatabase):
    """
    SQLite implementation of the database interface for user operations.
    """
    def __init__(self):
        self.db_path = settings.SQLITE_DB_PATH
        self._create_table()

    def _get_connection(self):
        return sqlite3.connect(self.db_path)

    def _create_table(self):
        """Creates the users table if it doesn't exist."""
        conn = self._get_connection()
        cursor = conn.cursor()
        # --- ADDED NEW COLUMNS TO THE TABLE DEFINITION ---
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id TEXT PRIMARY KEY,
                username TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                gender TEXT,
                age INTEGER,
                DOB TEXT
            )
        ''')
        conn.commit()
        conn.close()

    def create_user(self, user_model: UserModel) -> UserModel:
        user_model.user_id = str(uuid.uuid4()) # Generate a unique ID
        conn = self._get_connection()
        cursor = conn.cursor()
        # --- ADDED NEW COLUMNS TO THE INSERT STATEMENT ---
        cursor.execute(
            "INSERT INTO users (user_id, username, email, password_hash, gender, age, DOB) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                user_model.user_id,
                user_model.username,
                user_model.email,
                user_model.password_hash,
                user_model.gender,
                user_model.age,
                user_model.DOB.isoformat() if user_model.DOB else None # Store date as string
            )
        )
        conn.commit()
        conn.close()
        return user_model
    
    # Helper to convert a database row into a UserModel
    def _row_to_model(self, row: sqlite3.Row) -> UserModel:
        row_dict = dict(row)
        dob_str = row_dict.get('DOB')
        if dob_str:
            row_dict['DOB'] = datetime.fromisoformat(dob_str)
        return UserModel(**row_dict)

    def get_user(self, user_id: str) -> Optional[UserModel]:
        conn = self._get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
        row = cursor.fetchone()
        conn.close()
        return self._row_to_model(row) if row else None

    def get_all_users(self) -> List[UserModel]:
        conn = self._get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users")
        rows = cursor.fetchall()
        conn.close()
        return [self._row_to_model(row) for row in rows]

    def update_user(self, user_id: str, user_data: Dict) -> Optional[UserModel]:
        # No change needed here, the dynamic query handles new fields automatically!
        fields = ", ".join([f"{key} = ?" for key in user_data])
        values = list(user_data.values())
        values.append(user_id)

        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(f"UPDATE users SET {fields} WHERE user_id = ?", tuple(values))
        conn.commit()
        conn.close()
        
        if cursor.rowcount == 0:
            return None
        return self.get_user(user_id)

    def delete_user(self, user_id: str) -> bool:
        # No change needed here
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM users WHERE user_id = ?", (user_id,))
        conn.commit()
        conn.close()
        return cursor.rowcount > 0