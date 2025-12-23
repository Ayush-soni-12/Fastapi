from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr



class UserCreate(BaseModel):
    email:EmailStr
    password:str

    
class UserResponse(BaseModel):
    id:int
    email:EmailStr
    created_at:datetime

    class Config:
        orm_node = True

class UserLogin(BaseModel):
    email:EmailStr
    password:str

class TokenData(BaseModel):
    id: Optional[str] = None


class PostBase(BaseModel):
    title:str
    content:str
    published:bool = True

class PostCreate(PostBase):
    pass

class PostResponse(PostBase):
    id:int
    created_at:datetime
    owner_id:int
    owner:UserResponse

    class Config:
        orm_mode = True