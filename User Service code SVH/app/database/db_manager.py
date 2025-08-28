# app/database/db_manager.py

from config import settings
from app.database.db_factory import create_database

class DatabaseManager:
    """
    Manages the single instance of the database connection.
    This implements the Singleton pattern.
    """
    _instance = None

    @classmethod
    def get_database(cls):
        """
        Gets the single database instance, creating it if it doesn't exist.
        """
        if cls._instance is None:
            db_type = settings.DATABASE_TYPE
            cls._instance = create_database(db_type)
        return cls._instance

# A simpler way to use it across the app
db_manager = DatabaseManager()