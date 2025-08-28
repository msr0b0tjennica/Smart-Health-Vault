# app/database/db_interface.py

from abc import ABC, abstractmethod
from typing import List, Optional, Dict
from app.models.user_model import UserModel

class IDatabase(ABC):
    """
    Interface defining the contract for all database implementations.
    Any database class we create must implement these methods.
    """
    @abstractmethod
    def create_user(self, user_model: UserModel) -> UserModel:
        pass

    @abstractmethod
    def get_user(self, user_id: str) -> Optional[UserModel]:
        pass

    @abstractmethod
    def get_all_users(self) -> List[UserModel]:
        pass

    @abstractmethod
    def update_user(self, user_id: str, user_data: Dict) -> Optional[UserModel]:
        pass

    @abstractmethod
    def delete_user(self, user_id: str) -> bool:
        pass