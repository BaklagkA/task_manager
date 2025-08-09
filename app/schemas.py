from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class TaskBase(BaseModel):
    title: str
    content: str
    completed: bool = False
class TaskCreate(TaskBase):
    pass


class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime
    class Config:
        from_attributes = True

class Task(TaskBase):
    id: int
    created_at : datetime
    owner_id: int
    owner: Optional[UserOut]
    class Config:
        from_attributes = True

class TaskOut(BaseModel):
    Task: Task
    votes: int
    class Config:
        from_attributes = True

class UserCreate(BaseModel):
    email: EmailStr
    password: str



class UserLogin(BaseModel):
    email: EmailStr
    password: str



class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    id: Optional[str] = None

