# config.py

import os
from dotenv import load_dotenv
from app.database.db_type import DBType

# Load environment variables from a .env file
load_dotenv()

class Config:
    """
    Application configuration settings.
    Reads from environment variables for flexibility.
    """
    # --- IMPORTANT: CHANGE THE DATABASE TYPE HERE ---
    # Change to DBType.MONGODB to use MongoDB
    # Change to DBType.SQLITE to use SQLite
    DATABASE_TYPE = DBType.SQLITE

    # SQLite Configuration
    SQLITE_DB_PATH = 'users.db'

    # MongoDB Configuration
    MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
    MONGO_DB_NAME = 'medical_db'

# Create a single instance of the config to be used across the app
settings = Config()