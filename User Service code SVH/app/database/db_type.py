# app/database/db_type.py

from enum import Enum

class DBType(Enum):
    """
    Enum to represent the different database types the application can use.
    """
    SQLITE = "sqlite"
    MONGODB = "mongodb"