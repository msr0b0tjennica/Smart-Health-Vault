# app/database/implementations/mongodb_user_db.py

from typing import List, Optional, Dict
from bson import ObjectId
from pymongo import MongoClient
from app.database.db_interface import IDatabase
from app.models.user_model import UserModel
from config import settings
from bson.errors import InvalidId

class MongoDBUserDatabase(IDatabase):
    """
    MongoDB implementation of the database interface for user operations.
    """
    def __init__(self):
        client = MongoClient(settings.MONGO_URI)
        db = client[settings.MONGO_DB_NAME]
        self.collection = db['users']

    def _from_mongo(self, doc: Dict) -> UserModel:
        """Converts a MongoDB document to a UserModel."""
        return UserModel(
            user_id=str(doc['_id']),
            username=doc['username'],
            email=doc['email'],
            password_hash=doc['password_hash'],
            gender=doc.get('gender'),
            age=doc.get('age'),
            DOB=doc.get('DOB')
        )

    def create_user(self, user_model: UserModel) -> UserModel:
        user_doc = user_model.to_dict()
        del user_doc['user_id']
        result = self.collection.insert_one(user_doc)
        user_model.user_id = str(result.inserted_id)
        return user_model

    # --- THIS METHOD IS NOW CORRECTLY INDENTED ---
    def get_user(self, user_id: str) -> Optional[UserModel]:
        """
        Gets a single user by their ID.
        Includes error handling for invalid ID formats.
        """
        try:
            # Convert the string user_id into a MongoDB ObjectId
            obj_id = ObjectId(user_id)
        except InvalidId:
            # If the string is not a valid ObjectId format, it can't be in the DB.
            return None
        
        doc = self.collection.find_one({'_id': obj_id})
        return self._from_mongo(doc) if doc else None

    # --- THE REST OF THE METHODS ARE NOW CORRECTLY INDENTED ---
    def get_all_users(self) -> List[UserModel]:
        docs = self.collection.find()
        return [self._from_mongo(doc) for doc in docs]

    def update_user(self, user_id: str, user_data: Dict) -> Optional[UserModel]:
        # Add error handling for the ID here as well for robustness
        try:
            obj_id = ObjectId(user_id)
        except InvalidId:
            return None
        
        result = self.collection.update_one(
            {'_id': obj_id},
            {'$set': user_data}
        )
        if result.matched_count == 0:
            return None
        return self.get_user(user_id)

    def delete_user(self, user_id: str) -> bool:
        # Add error handling for the ID here as well
        try:
            obj_id = ObjectId(user_id)
        except InvalidId:
            return False
            
        result = self.collection.delete_one({'_id': obj_id})
        return result.deleted_count > 0