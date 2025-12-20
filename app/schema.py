from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr

class PostBase(BaseModel):
    title:str
    content:str
    published:bool = True

class PostCreate(PostBase):
    pass

class PostResponse(PostBase):
    id:int
    created_at:datetime

    class Config:
        orm_mode = True

class UserCreate(BaseModel):
    email:EmailStr
    password:str

class UserResponse(BaseModel):
    email:EmailStr
    created_at:datetime

    class Config:
        orm_node = True

class UserLogin(BaseModel):
    email:EmailStr
    password:str

class TokenData(BaseModel):
    id: Optional[str] = None