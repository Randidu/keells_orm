from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class UserBase(BaseModel):
    name : str =Field(...,min_length=3, max_length=255)
    email : str

class UserCreate(UserBase):
    pass

class UserUpdate(BaseModel):
    name : Optional[str]=Field(None,max_length=255,min_length=1)
    email : Optional[str]

class UserResponse(UserBase):
    id : int

    class Config:
        from_attributes =True

class InvoicesBase(BaseModel):
    user_id :int
    amount : float = Field(...,gt=0)
    description : str = Field(...,max_length=400)

class InvoicesCreate(InvoicesBase):
    pass

class InvoicesUpdate(InvoicesBase):
    amount :Optional[int] = Field(...,gt=0)
    description :Optional[str] =Field(...,max_length=400)

class InvoicesResponse(InvoicesBase):
    id : int
    create_at :datetime

    class Config:
        from_attributes = True


