from fastapi import APIRouter, HTTPException
from typing import List
from models import User, UserCreate

router = APIRouter()

# Mock data store - in a real app this would be a database
users: List[User] = []

@router.post("/", response_model=User)
async def create_user(user: UserCreate):
    # Check if user already exists
    for existing_user in users:
        if existing_user.wallet_address == user.wallet_address:
            return existing_user
    
    # Create new user
    new_user = User(
        id=len(users) + 1,
        wallet_address=user.wallet_address
    )
    users.append(new_user)
    return new_user

@router.get("/{user_id}", response_model=User)
async def get_user(user_id: int):
    for user in users:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")

@router.get("/wallet/{wallet_address}", response_model=User)
async def get_user_by_wallet(wallet_address: str):
    for user in users:
        if user.wallet_address == wallet_address:
            return user
    raise HTTPException(status_code=404, detail="User not found")