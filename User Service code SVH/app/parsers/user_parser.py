# app/parsers/user_parser.py

from app.models.user_model import UserModel
from datetime import datetime

def json_to_user_model(data: dict) -> UserModel:
    """Converts a JSON dictionary to a UserModel instance."""

    dob_str = data.get('DOB')
    dob_obj = None
    if dob_str:
        try:
            # Attempt to parse ISO format string (e.g., "2000-01-30T00:00:00")
            # REMOVED .date() from the end of this line
            dob_obj = datetime.fromisoformat(dob_str.replace('Z', '+00:00'))
        except ValueError:
            # Handle cases like "YYYY-MM-DD"
            # REMOVED .date() from the end of this line
            dob_obj = datetime.strptime(dob_str, '%Y-%m-%d')

    return UserModel(
        username=data.get('username'),
        email=data.get('email'),
        password_hash=data.get('password_hash'),
        gender=data.get('gender'),
        age=data.get('age'),
        DOB=dob_obj # This is now a datetime object
    )

def user_model_to_json(model: UserModel) -> dict:
    """Converts a UserModel instance to a JSON dictionary."""
    return model.to_dict()