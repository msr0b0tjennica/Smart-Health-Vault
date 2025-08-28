from fastapi import APIRouter, HTTPException
from typing import List
from app.models.user_model import User, UserCreate, UserUpdate, UserLogin
from app.managers.user_manager import (
    get_all_users,
    get_user,
    add_user,
    update_user,
    delete_user,
    login_user
)

router = APIRouter()

@router.get("/", response_model=List[User])
def list_users():
    return get_all_users()

@router.get("/{user_id}", response_model=User)
def get_user_by_id(user_id: int):
    user = get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.post("/", response_model=User)
def create_user(user: UserCreate):
    return add_user(user)

@router.put("/{user_id}", response_model=User)
def update_user_by_id(user_id: int, user: UserUpdate):
    updated = update_user(user_id, user)
    if not updated:
        raise HTTPException(status_code=404, detail="User not found")
    return updated

@router.delete("/{user_id}")
def delete_user_by_id(user_id: int):
    deleted = delete_user(user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="User not found")
    return {"detail": "User deleted"}

@router.post("/login")
def login(user: UserLogin):
    result = login_user(user)
    if not result:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return result