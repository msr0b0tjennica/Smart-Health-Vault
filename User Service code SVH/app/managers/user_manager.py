from typing import List, Optional
from app.models.user_model import User, UserCreate, UserUpdate, UserLogin

# Dummy in-memory store for demonstration
users_db = [
    {"id": 1, "username": "alice", "email": "alice@example.com", "full_name": "Alice Smith", "password": "secret"},
    {"id": 2, "username": "bob", "email": "bob@example.com", "full_name": "Bob Jones", "password": "password"},
]

def get_all_users() -> List[User]:
    return [User(**u) for u in users_db]

def get_user(user_id: int) -> Optional[User]:
    for u in users_db:
        if u["id"] == user_id:
            return User(**u)
    return None

def add_user(user: UserCreate) -> User:
    new_id = max(u["id"] for u in users_db) + 1 if users_db else 1
    user_dict = user.dict()
    user_dict["id"] = new_id
    users_db.append(user_dict)
    return User(**user_dict)

def update_user(user_id: int, user: UserUpdate) -> Optional[User]:
    for u in users_db:
        if u["id"] == user_id:
            if user.email is not None:
                u["email"] = user.email
            if user.full_name is not None:
                u["full_name"] = user.full_name
            return User(**u)
    return None

def delete_user(user_id: int) -> bool:
    for i, u in enumerate(users_db):
        if u["id"] == user_id:
            del users_db[i]
            return True
    return False

def login_user(user: UserLogin):
    for u in users_db:
        if u["username"] == user.username and u["password"] == user.password:
            return {"message": "Login successful", "user_id": u["id"]}
    return None