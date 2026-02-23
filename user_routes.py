from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from api_models import UserCreate, UserResponse, UserUpdate
from database_config import get_db
from user_repository import UserRepository

router = APIRouter(prefix="/user", tags=["user"])

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(user_create: UserCreate, db: AsyncSession = Depends(get_db)):
    user_repo = UserRepository(db)
    exiting_user = await user_repo.get_user_by_email(user_create.email)

    if exiting_user:
        return HTTPException(status_code=status.HTTP_409_CONFLICT,detail="User with email already exists")
    user = await user_repo.create(user_create)
    return user

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int, db: AsyncSession = Depends(get_db)):
    user_repo = UserRepository(db)
    deleted_user = await user_repo.delete_user(user_id)
    if not deleted_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return {"detail": "User deleted successfully"}


@router.get("/{user_id}", response_model=UserResponse)
async def get_user_by_id(id: int, db: AsyncSession = Depends(get_db)):
    user_repo = UserRepository(db)
    user = await user_repo.get_user_by_id(id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user

@router.get("/", response_model=list[UserResponse])
async def get_all_user(skip: int = 0, limit: int = 20, db: AsyncSession = Depends(get_db)):
    user_repo = UserRepository(db)
    users = await user_repo.all_users(skip=skip, limit=limit)
    return users

@router.put("/{user_id}", response_model=UserResponse, status_code=status.HTTP_200_OK)
async def update_user(user_id: int, user_update: UserUpdate, db: AsyncSession = Depends(get_db)):
    user_repo = UserRepository(db)
    updated_user = await user_repo.update_user(user_id, user_update)

    if updated_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return updated_user



