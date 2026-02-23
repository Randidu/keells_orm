from typing import Sequence
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from api_models import UserCreate, InvoicesCreate, UserUpdate
from models import User,Invoices


class UserRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, user_create: UserCreate) -> User:
        user = User(
            name=user_create.name,
            email=user_create.email
        )
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user

    async def get_user_by_id(self, id: int) -> User | None:
        query = select(User).where(User.id == id)
        result = await self.db.execute(query)
        user = result.scalars().first()
        return user

    async def get_user_by_email(self, email: str) -> User | None:
        query = select(User).where(User.email == email)
        result = await self.db.execute(query)
        user = result.scalars().first()
        return user

    async def all_users(self, skip: int = 0, limit: int = 20) -> Sequence[User]:
        query = select(User).offset(skip).limit(limit)
        result = await self.db.execute(query)
        return result.scalars().all()

    async def delete_user(self, user_id: int) -> User | None:
        query = select(User).where(User.id == user_id)
        result = await self.db.execute(query)
        user = result.scalars().first()

        if user is None:
            return None

        await self.db.delete(user)
        await self.db.commit()
        return user

    async def update_user(self, user_id: int, user_update: UserUpdate) -> User | None:
        query = select(User).where(User.id == user_id)
        result = await self.db.execute(query)
        user = result.scalars().first()

        if user is None:
            return None

        update_data = user_update.model_dump(exclude_unset=True)
        if update_data:
            for key,val in update_data.items():
                setattr(user,key,val)

        await self.db.commit()
        await self.db.refresh(user)
        return user

