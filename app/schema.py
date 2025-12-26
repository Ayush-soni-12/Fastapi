from datetime import datetime
from typing import Optional,List
from pydantic import BaseModel, EmailStr, Field



class UserCreate(BaseModel):
    email:EmailStr
    password:str

class UserLogin(BaseModel):
    email:EmailStr
    password:str

class PostBase(BaseModel):
    title:str
    content:str
    published:bool = True


class PostCreate(PostBase):
    pass

    
class UserResponse(BaseModel):
    id:int
    email:EmailStr
    created_at:datetime
    posts: List[PostBase]

    class Config:
        orm_mode = True


class TokenData(BaseModel):
    id: Optional[str] = None





class PostResponse(PostBase):
    id:int
    created_at:datetime
    owner_id:int
    owner:UserResponse
    

    class Config:
        orm_mode = True

class PostOut(BaseModel):
    posts:PostResponse
    votes:int

    class Config:
        orm_mode = True

class Vote(BaseModel):
    post_id:int     
    dir:int = Field(...,ge=0,le=1)