# app/database/db_factory.py

from app.database.db_type import DBType
from app.database.db_interface import IDatabase
from app.database.implementations.sqlite_user_db import SQLiteUserDatabase
from app.database.implementations.mongodb_user_db import MongoDBUserDatabase

def create_database(db_type: DBType) -> IDatabase:
    """
    Factory function that creates and returns a database instance
    based on the provided DBType.
    """
    if db_type == DBType.SQLITE:
        return SQLiteUserDatabase()
    elif db_type == DBType.MONGODB:
        return MongoDBUserDatabase()
    else:
        raise ValueError(f"Unsupported database type: {db_type}")